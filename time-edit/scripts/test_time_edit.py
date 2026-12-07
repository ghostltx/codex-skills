"""Offline regression tests. Fixtures stay in a new temporary directory."""

import tempfile
import unittest
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

import time_edit as t


class TimeEditTests(unittest.TestCase):
    def setUp(self):
        # Retain fixtures; never recursively delete a directory.
        self.root = Path(tempfile.mkdtemp(prefix="time-edit-test-"))

    def test_filename_rules(self):
        for name, expected in [("11.3meeting8.35", "8:35"), ("11.26-end20.32", "20:32"),
                               ("end08.05", "8:05"), ("end0.00", "0:00"), ("end23.59", "23:59")]:
            self.assertEqual(t.target_time(name), expected)
        for name in ("end24.00", "end8.60", "end8.5", "end123.45", "end8.35edited", "11.3meeting"):
            with self.assertRaises(ValueError):
                t.target_time(name)

    def fixture(self, bg=237, fg=30):
        im = Image.new("RGB", (400,600), (bg,)*3)
        d = ImageDraw.Draw(im)
        d.rectangle((40,25,48,44), fill=(fg,)*3)
        d.rectangle((56,25,65,44), fill=(fg,)*3)
        return im

    def test_polarity_and_cut_off_detection(self):
        for bg, fg in ((237,30),(17,255)):
            im = self.fixture(bg,fg)
            patch = im.crop((37,22,69,48))
            rect, actual_bg, actual_fg, alpha = t.foreground(patch)
            self.assertEqual(rect,[3,3,26,20])
            self.assertEqual(actual_bg.tolist(),[bg]*3)
            self.assertEqual(actual_fg.tolist(),[fg]*3)
            self.assertEqual(alpha.getextrema(),(0,255))
            with self.assertRaisesRegex(ValueError,"edge"):
                t.foreground(im.crop((43,22,69,48)))

    def test_rectangle_validation(self):
        self.assertEqual(t.padded([1,1,5,6],3,(20,20)),[0,0,9,10])
        for rect in ([-1,0,3,3],[0,0,0,3],[19,0,3,3],[1.5,0,3,3]):
            with self.assertRaises(ValueError):
                t.rect_box(rect,(20,20))

    def prepared_run(self):
        source = self.root / "source"
        source.mkdir()
        path = source / "example8.35.png"
        self.fixture().save(path)
        run = self.root / "run"
        t.scan(source,run)
        m = t.read_json(run / "manifest.json")
        m["items"][0].update(original_time="8:09",glyph_rect=[40,25,26,20],source_reviewed=True)
        t.write_json(run / "manifest.json",m)
        t.prepare(run)
        return run,path

    def test_reference_keeps_left_and_right_is_white(self):
        run,path = self.prepared_run()
        m = t.read_json(run / "manifest.json")
        item = m["items"][0]
        with Image.open(run / "reference.png") as im:
            self.assertTrue(np.all(np.asarray(t.crop(im,item["right_rect"])) == 255))
            old = Image.open(run / "crops/01-original.png")
            x,y,_,_ = item["left_rect"]
            enlarged = im.crop((x,y,x+old.width*m["scale"],y+old.height*m["scale"]))
            self.assertTrue(np.array_equal(np.asarray(enlarged)[::m["scale"],::m["scale"]],np.asarray(old)))
            self.assertEqual(im.width % 16,0)
            self.assertEqual(im.height % 16,0)
        with self.assertRaises(ValueError):
            t.prepare(run)

    def test_isotropic_lettering_and_outside_pixels(self):
        generated = Image.new("RGB",(160,80),"white")
        ImageDraw.Draw(generated).rectangle((20,20,119,59), fill="black")
        source = self.fixture()
        item = {"glyph_rect":[40,25,26,20],"crop_rect":[37,22,32,26],
                "source_size":list(source.size),"background":[237]*3,"foreground":[30]*3}
        mask,pos = t.new_lettering(generated,{"generated_rect":[0,0,160,80]},item)
        self.assertEqual(mask.size,(52,22))
        result,rect = t.composite(source,item,mask,pos)
        outside = np.ones((600,400),bool)
        outside[rect[1]:rect[1]+rect[3],rect[0]:rect[0]+rect[2]] = False
        self.assertTrue(np.array_equal(np.asarray(result)[outside],np.asarray(source)[outside]))
        ImageDraw.Draw(source).rectangle((75,25,80,40),fill="red")
        with self.assertRaisesRegex(ValueError,"overlap"):
            t.composite(source,item,mask,pos)

    def review_fixture(self):
        run,path = self.prepared_run()
        m = t.read_json(run / "manifest.json")
        generated = Image.open(run / "reference.png").copy()
        item = m["items"][0]
        x,y,w,h = item["right_rect"]
        generated.paste((237,237,237),(x,y,x+w,y+h))
        ImageDraw.Draw(generated).rectangle((x+12,y+12,x+80,y+91),fill=(30,30,30))
        generated_path = run / "generated.png"
        generated.save(generated_path)
        t.comparison(run,generated_path)
        return run,path

    def test_unapproved_paste_does_not_write_output(self):
        run,path = self.review_fixture()
        before = t.digest(path)
        with self.assertRaisesRegex(ValueError,"STOP"):
            t.paste(run)
        self.assertEqual(t.digest(path),before)
        self.assertEqual(len(list(path.parent.iterdir())),1)

    def test_approved_fixture_and_collision(self):
        run,path = self.review_fixture()
        r = t.read_json(run / "review.json")
        r.update(user_approved=True,approval_message="TEST FIXTURE approval only")
        r["rows"][0].update(checked_time="8:35",style_checked=True,status="passed")
        t.write_json(run / "review.json",r)
        original_hash=t.digest(path)
        t.paste(run)
        first=t.read_json(run / "results.json")[0]
        self.assertEqual(first["status"],"saved_needs_final_visual_check")
        self.assertEqual(first["outside_max_error"],0)
        t.paste(run)
        second=t.read_json(run / "results.json")[0]
        self.assertNotEqual(first["output"],second["output"])
        self.assertEqual(t.digest(path),original_hash)
        r["rows"][0]["generated_rect"][0]+=1
        with self.assertRaisesRegex(ValueError,"rectangles changed"):
            t.check_approval(run,r)

    def test_changed_source_and_preview_invalidate_review(self):
        run,path = self.review_fixture()
        r=t.read_json(run / "review.json")
        r.update(user_approved=True,approval_message="TEST FIXTURE approval only")
        with (run / "comparison.png").open("ab") as stream:
            stream.write(b"changed")
        with self.assertRaisesRegex(ValueError,"stale"):
            t.check_approval(run,r)
        m=t.read_json(run / "manifest.json")
        with path.open("ab") as stream:
            stream.write(b"changed")
        with self.assertRaisesRegex(ValueError,"Source changed"):
            t.source_image(m["items"][0])

    def test_transparent_input_is_skipped(self):
        folder = self.root / "source"
        folder.mkdir()
        self.fixture().save(folder / "opaque8.35.png")
        Image.new("RGBA",(400,600),(0,0,0,0)).save(folder / "transparent8.35.png")
        run = self.root / "run"
        t.scan(folder,run)
        m=t.read_json(run / "manifest.json")
        self.assertEqual(len(m["items"]),1)
        self.assertEqual(len(m["skipped"]),1)
        self.assertIn("Transparent",m["skipped"][0]["reason"])

    def test_jpeg_paste_preserves_format_and_dimensions(self):
        folder=self.root / "source"
        folder.mkdir()
        path=folder / "photo8.35.jpg"
        self.fixture().save(path,quality=95)
        run=self.root / "run"
        t.scan(folder,run)
        m=t.read_json(run / "manifest.json")
        m["items"][0].update(original_time="8:09",glyph_rect=[40,25,26,20],source_reviewed=True)
        t.write_json(run / "manifest.json",m)
        t.prepare(run)
        m=t.read_json(run / "manifest.json")
        im=Image.open(run / "reference.png").copy()
        x,y,w,h=m["items"][0]["right_rect"]
        im.paste((237,)*3,(x,y,x+w,y+h))
        ImageDraw.Draw(im).rectangle((x+12,y+12,x+80,y+91),fill=(30,)*3)
        im.save(run / "generated.png")
        t.comparison(run,run / "generated.png")
        r=t.read_json(run / "review.json")
        r.update(user_approved=True,approval_message="TEST FIXTURE approval only")
        r["rows"][0].update(checked_time="8:35",style_checked=True,status="passed")
        t.write_json(run / "review.json",r)
        before=t.digest(path)
        t.paste(run)
        result=t.read_json(run / "results.json")[0]
        self.assertEqual(result["status"],"saved_needs_final_visual_check")
        with Image.open(result["output"]) as saved:
            self.assertEqual(saved.format,"JPEG")
            self.assertEqual(saved.size,(400,600))
        self.assertEqual(t.digest(path),before)


if __name__ == "__main__":
    unittest.main()
