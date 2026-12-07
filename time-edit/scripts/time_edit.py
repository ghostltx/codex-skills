"""Local, review-gated helpers for OpenLux status-bar time editing.

Requires Pillow and NumPy. Never calls a generation API or authorizes a review.
All rectangles use [x, y, width, height] in the named image's pixel coordinates.
"""

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont, JpegImagePlugin


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def write_json(path, data):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def target_time(stem):
    match = re.search(r"(?<![\d.])(\d{1,2})\.(\d{2})$", stem)
    if not match:
        raise ValueError("Filename must end in H.MM or HH.MM")
    hour, minute = match.groups()
    if int(hour) > 23 or int(minute) > 59:
        raise ValueError("Invalid hour or minute")
    return f"{int(hour)}:{minute}"


def natural_key(path):
    return [int(s) if s.isdigit() else s.casefold() for s in re.split(r"(\d+)", path.name)]


def rect_box(rect, size):
    if len(rect) != 4 or any(type(v) is not int for v in rect):
        raise ValueError("Rectangle needs four integer pixel values")
    x, y, w, h = rect
    if min(x, y) < 0 or min(w, h) <= 0 or x + w > size[0] or y + h > size[1]:
        raise ValueError(f"Rectangle outside image: {rect}, image={size}")
    return x, y, x + w, y + h


def crop(im, rect):
    return im.crop(rect_box(rect, im.size))


def padded(rect, amount, size):
    x, y, w, h = rect
    x0, y0 = max(0, x - amount), max(0, y - amount)
    return [x0, y0, min(size[0], x + w + amount) - x0,
            min(size[1], y + h + amount) - y0]


def foreground(im):
    a = np.asarray(im.convert("RGB"), dtype=float)
    border = np.concatenate((a[:1].reshape(-1, 3), a[-1:].reshape(-1, 3),
                             a[:, :1].reshape(-1, 3), a[:, -1:].reshape(-1, 3)))
    bg = np.median(border, axis=0)
    if np.percentile(np.max(np.abs(border - bg), axis=1), 95) > 10:
        raise ValueError("Nonuniform background or lettering touches crop edge; review the crop")
    distance = np.linalg.norm(a - bg, axis=2)
    peak = float(np.percentile(distance, 99))
    if peak < 25:
        raise ValueError("No reliably contrasted lettering found")
    mask = distance > max(20, peak * 0.18)
    yy, xx = np.where(mask)
    bounds = [int(xx.min()), int(yy.min()), int(xx.max() - xx.min() + 1),
              int(yy.max() - yy.min() + 1)]
    if min(bounds[0], bounds[1], im.width-bounds[0]-bounds[2], im.height-bounds[1]-bounds[3]) < 2:
        raise ValueError("Lettering touches crop edge; widen the crop before continuing")
    fg = np.median(a[distance >= peak * 0.90], axis=0)
    direction = fg - bg
    alpha = np.clip(np.sum((a - bg) * direction, axis=2) / np.dot(direction, direction), 0, 1)
    alpha[alpha < 0.025] = 0
    return bounds, bg, fg, Image.fromarray(np.uint8(np.round(alpha * 255)))


def font(size=18):
    for path in ("C:/Windows/Fonts/msyh.ttc", "C:/Windows/Fonts/arial.ttf"):
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)


def source_image(item):
    if digest(item["source"]) != item["source_sha256"]:
        raise ValueError(f"Source changed: {item['source']}")
    im = Image.open(item["source"])
    if list(im.size) != item["source_size"]:
        raise ValueError("Source dimensions changed")
    return im


def scan(folder, run):
    run.mkdir(parents=True, exist_ok=False)
    items, skipped, strips = [], [], []
    for path in sorted(folder.iterdir(), key=natural_key):
        if not path.is_file() or path.suffix.lower() not in (".png", ".jpg", ".jpeg", ".webp"):
            continue
        try:
            target = target_time(path.stem)
        except ValueError as error:
            skipped.append({"source": str(path.resolve()), "reason": str(error)})
            continue
        with Image.open(path) as im:
            if "A" in im.getbands() and im.getchannel("A").getextrema() != (255, 255) or "transparency" in im.info:
                skipped.append({"source": str(path.resolve()), "reason": "Transparent images need explicit review"})
                continue
            if im.getexif().get(274, 1) != 1:
                skipped.append({"source": str(path.resolve()), "reason": "EXIF orientation needs explicit review"})
                continue
            roi = [0, 0, round(im.width * 0.35), round(im.height * 0.055)]
            strip = crop(im.convert("RGB"), roi)
            try:
                bounds, _, _, _ = foreground(strip)
            except ValueError:
                bounds = None
            items.append({"id": len(items) + 1, "source": str(path.resolve()),
                          "source_sha256": digest(path), "source_size": list(im.size),
                          "source_format": im.format, "target_time": target,
                          "original_time": "", "glyph_rect": bounds, "source_reviewed": False})
            strips.append((f"{len(items):02d}  {path.name}  -> {target}", strip, bounds))
    if not items:
        raise ValueError("No valid input images")
    sheet = Image.new("RGB", (640, sum(im.height + 36 for _, im, _ in strips)), "#dddddd")
    draw = ImageDraw.Draw(sheet)
    y = 0
    for label, im, bounds in strips:
        draw.text((8, y + 5), label, fill="black", font=font(17))
        sheet.paste(im, (8, y + 32))
        if bounds:
            x, gy, w, h = bounds
            draw.rectangle((8+x-3, y+32+gy-3, 8+x+w+3, y+32+gy+h+3), outline="#d53535", width=1)
        y += im.height + 36
    sheet.save(run / "source-inspection.png")
    write_json(run / "manifest.json", {"version": 1, "state": "source_review_required",
                                      "padding": 3, "items": items, "skipped": skipped})
    print(str(run / "source-inspection.png"))


def prepare(run):
    m = read_json(run / "manifest.json")
    if (run / "reference.png").exists():
        raise ValueError("Reference already exists; use a new run to avoid stale review records")
    rows = []
    for item in m["items"]:
        if item["source_reviewed"] is not True or not re.fullmatch(r"\d{1,2}:\d{2}", item["original_time"]):
            raise ValueError(f"Inspect and record source time and rectangle for row {item['id']}")
        with source_image(item) as source:
            rect_box(item["glyph_rect"], source.size)
            rect = padded(item["glyph_rect"], m["padding"], source.size)
            patch = crop(source.convert("RGB"), rect)
            _, bg, fg, _ = foreground(patch)
            item.update(crop_rect=rect, background=np.uint8(bg).tolist(), foreground=np.uint8(fg).tolist())
            # Reserve room for extra digits, without changing the original's glyph scale.
            reserve = math.ceil(item["glyph_rect"][2] * max(1, len(item["target_time"]) / len(item["original_time"])) * 1.2)
            rows.append((item, patch, max(rect[2], reserve + 6)))
    gap, margin = 24, 24
    cell_w = max(r[2] for r in rows) + 24
    height = margin * 2 + sum(p.height + gap for _, p, _ in rows)
    width = max(margin * 2 + cell_w * 2 + gap, math.ceil(height / 3))
    cell_w = (width - margin * 2 - gap) // 2
    scale = min(4, 3840 // max(width, height), int(math.sqrt(8294400 / (width*height))))
    if scale < 1:
        raise ValueError("Batch too tall; prepare smaller groups, keeping two columns per group")
    out_w, out_h = max(768, math.ceil(width * scale / 16) * 16), max(896, math.ceil(height * scale / 16) * 16)
    out_w = max(out_w, math.ceil(out_h / 3 / 16) * 16)
    out_h = max(out_h, math.ceil(out_w / 3 / 16) * 16)
    if not 1/3 <= out_w/out_h <= 3 or not 655360 <= out_w*out_h <= 8294400:
        raise ValueError("Batch canvas outside OpenLux limits; add outer padding or split rows")
    sheet = Image.new("RGB", (out_w, out_h), "white")
    y = margin
    (run / "crops").mkdir(exist_ok=True)
    for item, patch, _ in rows:
        patch.save(run / "crops" / f"{item['id']:02d}-original.png")
        left = [margin * scale, y * scale, cell_w * scale, patch.height * scale]
        right = [(margin + cell_w + gap) * scale, y * scale, cell_w * scale, patch.height * scale]
        bg = tuple(item["background"])
        sheet.paste(bg, rect_box(left, sheet.size))
        sheet.paste(patch.resize((patch.width * scale, patch.height * scale), Image.Resampling.NEAREST), left[:2])
        item.update(left_rect=left, right_rect=right)
        y += patch.height + gap
    sheet.save(run / "reference.png")
    m.update(state="ready_for_generation", reference_size=list(sheet.size), scale=scale,
             reference_sha256=digest(run / "reference.png"))
    write_json(run / "manifest.json", m)
    instructions = [
        "Edit this two-column contact sheet. Keep the entire LEFT column exactly unchanged.",
        "The entire RIGHT column is intentionally plain WHITE with no prefilled background, boxes or marks.",
        "Generate a matching background patch AND the new time for each right row, paired to its left row at the same height.",
        "Copy the exact font family, stroke shapes, weight, pixel height, color, spacing and baseline from that left row.",
        "Different rows have DIFFERENT fonts and sizes. Do not normalize them or use one common font.",
        "Preserve the canvas, all row positions, margins, left backgrounds and two-column layout. No labels, borders or extra text.",
        "Each new right patch must copy its left patch's background color, including light gray and nearly black. Only the input is blank white.",
        "Right time starts at the same within-cell x offset and baseline as its left counterpart.",
        "Change only the requested digits. Single-digit hours MUST NOT have a leading zero.",
        "The complete top-to-bottom row mapping is:",
    ]
    instructions += [f"Row {i['id']}: left {i['original_time']} -> right {i['target_time']}" for i in m["items"]]
    (run / "prompt.txt").write_text("\n".join(instructions), encoding="utf-8")
    print(json.dumps({"reference": str(run / "reference.png"), "size": f"{out_w}x{out_h}", "rows": len(rows)}))


def result_rows(run, generated, rects=None):
    m = read_json(run / "manifest.json")
    if digest(run / "reference.png") != m["reference_sha256"]:
        raise ValueError("Reference changed after preparation")
    custom = read_json(rects) if rects else {}
    im = Image.open(generated).convert("RGB")
    sx, sy = im.width/m["reference_size"][0], im.height/m["reference_size"][1]
    rows = []
    for item in m["items"]:
        if str(item["id"]) in custom:
            rect = custom[str(item["id"])]
        else:
            x, y, w, h = item["right_rect"]
            rect = [round(x*sx), round(y*sy), round(w*sx), round(h*sy)]
        rows.append({"id": item["id"], "generated_rect": rect, "checked_time": "",
                     "style_checked": False, "status": "pending"})
    return m, im, rows


def new_lettering(im, row, item):
    patch = crop(im, row["generated_rect"])
    bounds, _, _, alpha = foreground(patch)
    # Use one isotropic scale: fitting to old width would squash a longer time.
    expanded = padded(bounds, 2, patch.size)
    mask = crop(alpha, expanded)
    factor = item["glyph_rect"][3] / bounds[3]
    size = (max(1, round(mask.width*factor)), max(1, round(mask.height*factor)))
    mask = mask.resize(size, Image.Resampling.LANCZOS)
    x = item["glyph_rect"][0] - round((bounds[0]-expanded[0])*factor)
    y = item["glyph_rect"][1] - round((bounds[1]-expanded[1])*factor)
    rect_box([x, y, *mask.size], item["source_size"])
    return mask, (x, y)


def comparison(run, generated, rects=None):
    m, im, rows = result_rows(run, generated, rects)
    tiles = []
    (run / "new-time").mkdir(exist_ok=True)
    for item, row in zip(m["items"], rows):
        old = Image.open(run / "crops" / f"{item['id']:02d}-original.png").convert("RGB")
        try:
            mask, position = new_lettering(im, row, item)
            dx, dy = position[0]-item["crop_rect"][0], position[1]-item["crop_rect"][1]
            if min(dx, dy) < 0:
                raise ValueError("Lettering extends beyond reviewed crop origin")
            new = Image.new("RGB", (max(old.width, dx+mask.width+3), max(old.height,dy+mask.height+3)), tuple(item["background"]))
            new.paste(tuple(item["foreground"]), (dx, dy, dx+mask.width, dy+mask.height), mask)
            new.save(run / "new-time" / f"{item['id']:02d}-candidate.png")
            raw = crop(im, row["generated_rect"])
            raw.save(run / "new-time" / f"{item['id']:02d}-raw.png")
            row["status"] = "needs_visual_review"
        except ValueError as error:
            new = Image.new("RGB", old.size, "#ffdcdc")
            ImageDraw.Draw(new).text((3, 3), "Extraction failed", fill="#9b1c1c", font=font(10))
            row.update(status="failed", error=str(error))
        tiles.append((item, old, new))
    zoom, col_w = 3, max(max(a.width, b.width) for _, a, b in tiles)*3 + 30
    sheet = Image.new("RGB", (col_w*2+30, sum(max(a.height,b.height)*zoom+44 for _,a,b in tiles)+36), "#e5e7eb")
    d = ImageDraw.Draw(sheet)
    d.text((12, 8), "Original", font=font(), fill="black")
    d.text((col_w+18, 8), "New time (preview only)", font=font(), fill="black")
    y = 36
    for item, old, new in tiles:
        d.text((12,y), f"{item['id']:02d}  {Path(item['source']).name}   -> {item['target_time']}", font=font(15), fill="black")
        sheet.paste(old.resize((old.width*zoom,old.height*zoom), Image.Resampling.NEAREST), (12,y+28))
        sheet.paste(new.resize((new.width*zoom,new.height*zoom), Image.Resampling.NEAREST), (col_w+18,y+28))
        y += max(old.height,new.height)*zoom+44
    sheet.save(run / "comparison.png")
    review = {"generated": str(Path(generated).resolve()), "generated_sha256": digest(generated),
              "manifest_sha256": digest(run / "manifest.json"),
              "comparison_sha256": digest(run / "comparison.png"),
              "user_approved": False, "approval_message": "", "rows": rows}
    review["rects_sha256"] = hashlib.sha256(json.dumps([r["generated_rect"] for r in rows]).encode()).hexdigest()
    write_json(run / "review.json", review)
    print(json.dumps({"comparison": str(run / "comparison.png"), "state": "awaiting_visual_review_and_user_approval"}))


def check_approval(run, review):
    if review.get("user_approved") is not True or not review.get("approval_message", "").strip():
        raise ValueError("STOP: show the comparison and wait for the user's explicit continue instruction")
    if hashlib.sha256(json.dumps([r["generated_rect"] for r in review["rows"]]).encode()).hexdigest() != review["rects_sha256"]:
        raise ValueError("Generated rectangles changed; rebuild comparison and obtain new approval")
    for key, path in (("manifest_sha256", run / "manifest.json"),
                      ("comparison_sha256", run / "comparison.png"),
                      ("generated_sha256", Path(review["generated"]))):
        if digest(path) != review[key]:
            raise ValueError(f"Review is stale: {key}; show a new comparison and obtain new approval")


def composite(source, item, mask, position):
    original = source.convert("RGB")
    result = original.copy()
    old_rect = item["crop_rect"]
    x, y = position
    union = [min(old_rect[0],x), min(old_rect[1],y),
             max(old_rect[0]+old_rect[2],x+mask.width), max(old_rect[1]+old_rect[3],y+mask.height)]
    rect = [union[0],union[1],union[2]-union[0],union[3]-union[1]]
    rect_box(rect, source.size)
    # Refuse to erase neighbouring content in newly needed space.
    a = np.asarray(crop(original, rect), dtype=float)
    free = np.ones(a.shape[:2], dtype=bool)
    ox, oy, ow, oh = old_rect
    free[oy-rect[1]:oy-rect[1]+oh,ox-rect[0]:ox-rect[0]+ow] = False
    if free.any() and np.max(np.abs(a[free]-item["background"])) > 18:
        raise ValueError("New time would overlap non-background content")
    result.paste(tuple(item["background"]), rect_box(old_rect, source.size))
    result.paste(tuple(item["foreground"]), (x,y,x+mask.width,y+mask.height), mask)
    changed = np.any(np.asarray(result) != np.asarray(original), axis=2)
    changed[rect[1]:rect[1]+rect[3],rect[0]:rect[0]+rect[2]] = False
    if changed.any():
        raise ValueError("Pixels changed outside the edit rectangle")
    return result, rect


def paste(run):
    m, review = read_json(run / "manifest.json"), read_json(run / "review.json")
    check_approval(run, review)
    if [r["id"] for r in review["rows"]] != [i["id"] for i in m["items"]]:
        raise ValueError("Review row order does not match manifest")
    generated = Image.open(review["generated"]).convert("RGB")
    results = []
    for item, row in zip(m["items"], review["rows"]):
        entry = {"id":item["id"], "source":item["source"], "target_time":item["target_time"]}
        try:
            if row["checked_time"] != item["target_time"] or row["style_checked"] is not True or row["status"] != "passed":
                raise ValueError("Generated characters and style have not passed visual review")
            with source_image(item) as source:
                mask, position = new_lettering(generated, row, item)
                result, rect = composite(source, item, mask, position)
                path = Path(item["source"])
                output = path.with_name(path.stem + "\u4fee\u6539\u540e" + path.suffix)
                index = 2
                while output.exists():
                    output = path.with_name(path.stem + f"\u4fee\u6539\u540e_{index}" + path.suffix)
                    index += 1
                options = {}
                if source.info.get("icc_profile"):
                    options["icc_profile"] = source.info["icc_profile"]
                if item["source_format"] == "JPEG":
                    options.update(qtables=source.quantization, subsampling=JpegImagePlugin.get_sampling(source))
                elif item["source_format"] == "WEBP":
                    options.update(lossless=True)
                with output.open("xb") as stream:
                    result.save(stream, format=item["source_format"], **options)
                with Image.open(output) as saved:
                    diff = np.abs(np.asarray(saved.convert("RGB"),dtype=int)-np.asarray(source.convert("RGB"),dtype=int))
                    outside = np.ones(diff.shape[:2],dtype=bool)
                    outside[rect[1]:rect[1]+rect[3],rect[0]:rect[0]+rect[2]] = False
                    if item["source_format"] == "PNG" and diff[outside].any():
                        raise ValueError("Saved PNG changed pixels outside time area")
                    entry.update(output=str(output), edit_rect=rect, outside_mean_error=float(diff[outside].mean()),
                                 outside_max_error=int(diff[outside].max()), status="saved_needs_final_visual_check")
        except (ValueError,OSError) as error:
            entry.update(status="failed", error=str(error))
        results.append(entry)
    write_json(run / "results.json", results)
    print(json.dumps(results,ensure_ascii=False))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("scan"); p.add_argument("folder",type=Path); p.add_argument("run",type=Path)
    p = sub.add_parser("prepare"); p.add_argument("run",type=Path)
    p = sub.add_parser("compare"); p.add_argument("run",type=Path); p.add_argument("generated",type=Path); p.add_argument("--rects",type=Path)
    p = sub.add_parser("paste"); p.add_argument("run",type=Path)
    args = parser.parse_args()
    if args.command == "scan": scan(args.folder.resolve(), args.run.resolve())
    elif args.command == "prepare": prepare(args.run.resolve())
    elif args.command == "compare": comparison(args.run.resolve(),args.generated.resolve(),args.rects)
    elif args.command == "paste": paste(args.run.resolve())


if __name__ == "__main__":
    main()
