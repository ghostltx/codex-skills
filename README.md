# 个人 Codex Skills

这个仓库用于保存个人 Codex skills，并通过版本 Tag 支持回滚和跨设备同步。

## 版本说明

### v1.53

更新 `time-edit/` 截图时间修改技能：

- 改用 OpenLux 生成左原始、右新时间的双列拼版对比图，展示对比图并经用户明确确认后再执行贴回。
- 单数字小时不自动补零（如 `8.35` → `8:35`），按原图字体、字重、颜色、基线与尺寸独立匹配。
- 新增 `scripts/time_edit.py` 本地辅助脚本与 `scripts/test_time_edit.py` 单元测试，覆盖裁剪准备、双列对比、审核记录校验与安全贴回。
- 调整修改后成品的交付方式，支持只提供结果文件夹链接及最终视觉检查。

### v1.52

更新 `openlux/` 默认模型为 `gpt-image-2.6-sunburst-c`，保留 `gpt-image-2.5-sunburst-c` 作为显式可选模型。

### v1.51

新增 `openlux/` 图像生成技能，支持通过 OpenLux API 文生图和参考图编辑。包含标准库 Python 脚本、自动尺寸计算、URL/Base64 返回处理及不发送请求的参数检查；API 凭据仅从环境变量读取。

### v1.50

移除不再需要的 `fantui/` 技能，保留 `5s-fantui/` 作为图片提示词反推入口。

### v1.48

移除 `hive-ai-content-check/` 技能，新增 `sightengine-ai-check/` 图片 AI 检测技能：

- 下线 Hive 检测相关目录与白名单规则。
- 新增 `sightengine-ai-check/`，基于 Sightengine API 检测图片是否为 AI 生成。
- 结果以纯 Markdown 与彩色圆点/状态 Emoji 配合字符进度条输出，杜绝原生 HTML 标签。
- 凭据由环境变量或 `notepad.md` 动态获取，保障 secret 安全。

### v1.47

更新 `rh100-t2i-i2i_US/` 的提交后行为：文生图、图生图和批量提交默认打印 RunningHub 任务页链接，不再自动打开浏览器；用户明确要求时可加 `--open` 手动打开。同步修订技能说明和 API 参考，并保留旧 `--no-open` 参数兼容。

### v1.46

将截图时间修改技能统一更名为 `time-edit/` (显示名称：`Time-edit`)，并同步更新 Skill frontmatter、Codex 展示名称和仓库白名单。更新入口说明，使其反映当前默认使用 ImageGen 的工作流。
### v1.45

更新 `screenshot-time-edit/` 截图时间修改技能，统一使用 ImageGen 生成新时间字形，并强化本地合成后的背景验收：

- 支持从文件名解析目标时间，按输入顺序批量拼版并映射回各自原图。
- 只将审核通过的时间字形贴回原图，保留源文件、画布尺寸和比例，成品保存在原图同目录并追加“修改后”。
- 明确区分文字前景与时间区域真实底色，避免把拼版外围白色误当作原图状态栏背景。
- 增加贴回后的局部底色、色块、接缝、残影和光晕检查；异常时修复并复核，不通过不交付。

### v1.44

新增 `5s-fantui/` 图片提示词反推技能，支持跨设备同步使用：

- 按任务目标及 Subject、Style、Shot、Setting、Scene lighting 五个维度拆解参考图片。
- 默认输出中文视觉分析和可一键复制的英文提示词代码块，准确保留画面文案。
- 优先读取本地图片，区分可见事实与创作建议；明确反推与生成、复刻与重新设计的处理规则。
- 包含技能说明与 Codex 入口配置。

### v1.43

`v1.43` 将一批已在本机使用的个人技能纳入版本库，并更新 `comfyui-scene-split` 与两套 Banana 图像生成入口：

- 新增搜索、品牌、设计系统、详情页、PSD、宠物、批量水印、夸克网盘、合成表演者标签和 UI/UX 相关技能。
- 新增 `rh100-banana-pro-us/` 与 `rh100-t2i-i2i-banana2-us/`，便于跨设备使用两套 Banana 图像生成工作流。
- 更新 `comfyui-scene-split/`，保持场景拆分工作流与当前本机版本一致。
- 排除构建产物、Python 缓存、嵌套 Git 元数据及夸克网盘的设备认证与搜索运行数据，仓库只保存可复用的技能源码和说明。

简而言之，`v1.43` 扩大了个人 Skills 的跨设备同步范围，同时保持仓库内容可复用、可维护。

### v1.42

`v1.42` 删除已弃用的 `rh100-t2i-i2i/`（中国站标准版 RunningHub G-2）技能及其提交、批处理、下载脚本与 API 说明：

- 移除重复且当前不再使用的标准版入口，避免与 `rh100-t2i-i2i_US/` 混淆。
- 后续若需要 RunningHub US GPT-Image-2.5 生图或编辑，统一使用 `rh100-t2i-i2i_US/`。
- 删除仅影响该独立技能目录；其他个人技能保持不变。

简而言之，`v1.42` 清理废弃的标准版 RH100 入口，使技能列表更明确。

### v1.41

`v1.41` 新增并发布 `comfyui-scene-split/`，用于把带人物和桌椅的场景图拆成可在 ComfyUI 重新合成的素材：

- 自动识别人物；有人时输出保持动作、构图与画幅的白底人物图，无人时跳过人物图。
- 生成去除人物、桌椅、文字和标识后的自然补全背景图，并保留原场景光线、透视和环境细节。
- 同时保存一段英文全场景提示词，完整记录人物、环境和桌椅特征，方便分别渲染家具后合成。
- 每次任务都在桌面按原图文件名创建文件夹，保存人物图、背景图和提示词 TXT，避免与其他素材混淆。

简而言之，`v1.41` 为 ComfyUI 场景重组提供了人物、背景和家具提示词三份对齐素材。

### v1.40

`v1.40` 升级 `rh100-t2i-i2i_US/` 至 RunningHub US GPT-Image-2.5 官方 Token 三模式入口：

- 文生图固定使用 Sunburst 文生图路由。
- 图生图默认使用 Sunburst 高精度编辑；支持最多 16 张参考图、背景、质量与输出格式参数。
- 新增 Flare 高速图生图，但只有用户明确要求 “Flare” 或“高速图生图”时才会启用，避免默认牺牲精修优先级。
- 批处理脚本、API 参考、界面默认提示和离线模拟测试同步更新；保留提交后确认下载的既有流程。

简而言之，`v1.40` 让 US 图像 skill 同时提供文生图、默认高精度图生图和按需高速图生图三种明确入口。

### v1.39

`v1.39` 新增并发布 `rh100-t2i-i2i_US/`，补充 RunningHub US 站的 GPT-Image-2 文生图与图生图调用入口：

- 新增 US 站 RH100 G-2 文生图、图生图、批量提交和结果下载脚本。
- US 版调用 `runninghub.ai` 接口，使用 `RUNNINGHUB_API_KEY_US`，与中国站标准版的 `RUNNINGHUB_API_KEY` 分开配置。
- 保持与标准版一致的自动路由规则：无参考图走文生图，提供本地图片或图片 URL 时走图生图。
- 保留提交后先确认、确认后再轮询和下载全部结果的工作流。
- 标准版 `rh100-t2i-i2i/` 继续调用中国站接口；两个版本均面向 RunningHub GPT-Image-2/G-2 低价通道。
### v1.38

`v1.38` 更新了 `rh100-t2i-i2i/` 的提交后交互和下载能力：

- 文生图与图生图提交后默认只输出 RunningHub 任务页链接，不再自动弹出浏览器。
- 保留 `--open` 作为用户明确要求时的可选浏览器打开参数，并兼容旧的 `--no-open` 参数。
- 新增文生图多变体批处理脚本，减少长 PowerShell 命令导致的执行拦截。
- 下载脚本新增 `--output-dir`，支持将全部结果直接保存到用户指定文件夹。
- 同步更新 G-2 文生图/图生图接口、任务确认和批量提交说明。

### v1.37

`v1.37` 补充发布了 RH100 API Key 统一配置后的仓库版本记录，便于跨设备同步时快速确认当前生效规则：

- 延续 `v1.36` 的约定：`rh100-t2i-i2i/` 只读取 `RUNNINGHUB_API_KEY`。
- 明确旧变量 `RH100_API_KEY` 不再作为 RH100 图片生成 skill 的配置入口。
- 保持 `--api-key` 单次运行入口可用，内部仍统一落到 `RUNNINGHUB_API_KEY`。

简而言之，`v1.37` 是一次发布记录补充版，用于确认 RH100 skill 的 API Key 配置已经统一完成。

### v1.36

`v1.36` 统一了 `rh100-t2i-i2i/` 的 RunningHub API Key 来源，避免同一个 skill 里存在多个环境变量别名：

- 文生图、图生图、批量图生图和下载脚本不再读取 `RH100_API_KEY`。
- 所有 RH100 调用统一直接读取 `RUNNINGHUB_API_KEY`。
- `--api-key` 临时传参仍可用于单次运行，但内部也会写入 `RUNNINGHUB_API_KEY`。
- `SKILL.md` 同步更新说明，避免后续继续配置旧的 `RH100_API_KEY`。

简而言之，`v1.36` 让 RH100 图片生成 skill 只认一个 RunningHub 密钥环境变量：`RUNNINGHUB_API_KEY`。

### v1.35

`v1.35` 清理了两套已经被统一 RH100 工作流替代的旧 GPT Image 2 skill：

- 删除 `RH-GPT-IMAGE-2-I2I/`，不再保留独立的旧图生图提交脚本和接口说明。
- 删除 `RH-GPT-IMAGE-2-T2I/`，不再保留独立的旧文生图生成、查询和下载脚本。
- 从 `.gitignore` 白名单移除这两个目录，避免它们以后被误加入仓库。
- 后续文生图和图生图统一使用 `rh100-t2i-i2i/`，由一个入口自动选择 T2I 或 I2I。

简而言之，`v1.35` 删除两套重复旧入口，仓库只保留当前统一的 RH100 图片生成流程。

### v1.34

`v1.34` 将重复的 RunningHub 图片生成入口整合为 `RH100-T2I/I2I`，统一文生图、图生图、提交确认和结果下载流程：

- 新增 `rh100-t2i-i2i/` 作为唯一 RH100 图片生成 skill；内部名称遵循小写连字符规范，界面显示为 `RH100-T2I/I2I`。
- 未提供参考图片时自动调用 RH100-T2I，提供本地图片或图片 URL 时自动调用 RH100-I2I。
- 提交成功后打开 RunningHub 任务页面，但不立即轮询；先询问用户是否下载全部图片。
- 用户确认下载后，轮询本次全部任务，并以第一个 `taskId` 在桌面创建文件夹，下载所有任务返回的全部图片。
- 新增 `scripts/rh100_download.py`，支持单个或多个 `taskId`，也支持从批量任务的 `rh100_jobs.json` 恢复下载。
- 删除重复或过时的 `RH-API/`、`RH100/`、`文生图/` 和 `图生图/` 仓库入口，减少调用时的路由混淆。

简而言之，`v1.34` 只保留一个明确的 RH100 生图入口：自动判断 T2I/I2I，提交后由用户决定是否下载，确认后统一保存到桌面任务文件夹。

### v1.33

`v1.33` 统一了 `文生图` 和 `图生图` 的单任务前台轮询策略，让生成完成后的下载等待更可控：

- `文生图/scripts/rh100_t2i.py` 默认轮询间隔保持为 `10` 秒，最大前台等待时间改为 `120` 秒。
- `图生图/scripts/rh100_i2i.py` 默认轮询间隔保持为 `10` 秒，最大前台等待时间改为 `120` 秒。
- 两个 skill 的 `SKILL.md` 示例命令和说明同步更新为 `--poll-seconds 10` 与 `--max-wait-seconds 120`。
- 这次只调整单任务脚本的前台等待策略，批处理脚本仍保留原有短窗口轮询规则。

简而言之，`v1.33` 让文生图和图生图在 Codex 前台生成时都按同一节奏等待：每 10 秒查一次，最多等 2 分钟，成功就下载。

### v1.32

`v1.32` 将 RH100 的两个独立生图 skill 改成中文命名，并同步优化默认使用入口：

- `RH100-T2I/` 更名为 `文生图/`，skill 名称、展示名、默认提示、命令示例路径和 API 参考标题同步改为“文生图”。
- `RH100-I2I/` 更名为 `图生图/`，skill 名称、展示名、默认提示、命令示例路径和 API 参考标题同步改为“图生图”。
- `文生图` 明确默认走快速路径：拿到提示词后直接调用脚本提交任务，只有用户显式要求等待时才轮询，只有用户要求提示词优化时才展开长分析。
- `图生图` 保留原有单任务和批处理脚本入口，下载文件名前缀改为 `tushengtu_`；`文生图` 下载文件名前缀改为 `wenshengtu_`。
- `.gitignore` 白名单同步从旧英文目录切换到中文目录，避免新目录被忽略。

简而言之，`v1.32` 让常用 RunningHub 生图能力直接以“文生图 / 图生图”出现，入口更直观，默认执行也更少绕路。

### v1.31

`v1.31` 新增并发布了 `XeliasAI PPT` 这个个人 skill，并把它加入仓库白名单，方便跨设备同步 HTML/PPTX/PDF 演示文稿生成能力：

- 将 `XeliasAI PPT/` 加入 `.gitignore` 白名单，允许它参与 git 跟踪、版本 Tag 和 GitHub Release 流程。
- 收录 `XeliasAI PPT` 的 skill 说明、风格预览图、12 套主题运行时、页面布局契约、示例 JSON 和渲染/导出脚本。
- 保留 skill 内部缓存排除规则，避免把 `project/node_modules/`、`project/output/`、截图、临时上传和日志一起发布。
- 该 skill 可用于把自然语言需求整理为 `goal.json`，生成可离线打开、可在浏览器编辑并支持导出 PPTX/PDF 的 HTML 横向翻页演示。

简而言之，`v1.31` 让 XeliasAI PPT 从本地可用能力变成可版本化同步和发布的正式个人 skill。

### v1.30

`v1.30` 新增了 `hive-ai-content-check` 这个个人 skill，并把它纳入仓库白名单，方便同步 Hive Moderation 的 AI 图像/深伪检测能力：

- 新增 `hive-ai-content-check/` 目录，包含面向 Hive AI content detection 的 skill 说明与参考链接。
- 将 `hive-ai-content-check` 加入仓库白名单，允许它参与 git 跟踪、版本 Tag 和 GitHub Release 流程。
- 该 skill 以后可用于回答 Hive 是否免费、每天多少次、以及如何解释检测结果界面。

简而言之，`v1.30` 让 Hive 检测相关内容从“临时可用”变成“可版本化发布”的正式个人 skill。

### v1.29

`v1.29` 统一了 `RH100-T2I` 的目录命名，并新增了三个个人 skill 的白名单和仓库收录：

- 将 `RH100-I2I`、`RH100-T2I` 和 `三板方桌` 加入仓库白名单，允许它们被 git 正常跟踪与同步。
- 现在 `RH100-T2I` 已统一与 `RH100-I2I` 保持同一命名风格。
- 为 `RH100-I2I` 与 `RH100-T2I` 补充缓存忽略规则，避免把 `__pycache__` 和 `.pyc` 文件一起发布。
- 这次发布后，这三个 skill 可以像其他个人 skill 一样参与版本 Tag 和 GitHub Release 流程。

简而言之，`v1.29` 让这三个 skill 从“本地可用但未入库”变成“可版本化发布”的正式个人 skills，并把 `RH100` 相关目录命名统一了。

### v1.28

`v1.28` 升级了 `amazon-plus-1.0` 的 Mode C 路线，把已停用的 `ZZ gpt-image-2 / T8Star` 选项彻底替换为 `RH100` 的 RunningHub 企业 API：

- `amazon-plus-1.0/SKILL.md` 中的 Mode C 从 `ZZ gpt-image-2` 改为 `RunningHub API`，对外展示为 `C: RunningHub API - (1K/2K-0.16/pic , 100-Connection)`。
- 自动路由规则同步更新：以后用户明确提到 `RH100`、`RunningHub API`、`RunningHub enterprise API` 或 `rhart-image-n-g31-flash/image-to-image` 时，直接走 Mode C。
- 删除 `amazon-plus-1.0` 中所有旧的 `ZZ gpt-image-2` / `T8Star` 功能说明、测试目录命名和完成汇报口径，避免继续把退役路线当成可用能力。
- 为 Mode C 补齐新的可执行工作流说明，明确通过 `RH100/scripts/rh100_batch.py` 提交、轮询、恢复和批量输出，不再依赖旧的 ZZ 路线。
- 更新 `amazon-plus-1.0/scripts/select_mode_cli.ps1` 和 `select_mode_dialog.ps1` 的单选文案，使交互界面与新 Mode C 定义保持一致。
- 本地回归测试已确认 `select_mode_cli.ps1` 可正常显示新选项并接受 `C` 返回结果，同时 `RH100` 的 `rh100.py --help` 与 `rh100_batch.py --help` 均能正常运行。

简而言之，`v1.28` 把 `amazon-plus-1.0` 的 C 选项正式切换成 `RH100` 高并发企业 API 路线，旧的 ZZ/T8Star 入口和说明已清理掉，后续使用和维护都会更统一。

### v1.27

`v1.27` 主要升级了 `RH100` 的 Codex 前台执行节奏和用户可见汇报格式，同时补充 `amazon-plus-1.0` 的短完成默认规则，目标是减少长任务时的断流风险，并让结果汇报更简洁：

- `RH100` 新增默认批量执行节奏：先 `submit`，约 `60` 秒后做第一次短轮询，再按约 `30` 秒间隔追加最多 `2` 次短轮询；到第 `3` 次检查仍未全完成时，停止长时间前台等待，直接汇报已完成和未完成数量。
- `RH100` 明确把 `stream disconnected before completion: Upstream request failed` 视为 Codex/工具传输中断风险场景，因此默认采用“短前台、多次短查”的方式替代持续长轮询。
- `RH100` 的进度汇报格式升级为按图片顺序展示的紧凑多列表格，使用 `✅` / `❌` 让用户一眼判断哪些图片已完成、哪些仍在运行。
- `RH100` 的完成汇报改为精简样式：结果目录使用 `📁`，墙钟耗时使用 `🕒`，金额使用 `💰`，默认不再展开冗长的逐文件输出列表，也不再显示 `consumeMoney = N/A`、`consumeCoins = N/A` 和记录文件段落。
- `amazon-plus-1.0` 新增 `Short Completion Default`：生成工具已落盘时，默认立刻汇报状态、数量、输出目录、耗时和可用费用字段，不自动继续做整理、QA 总览图或图片打开预览，除非用户明确要求。
- `amazon-plus-1.0` 同时收紧“Before final delivery”触发条件，只有当用户明确要求 Amazon-ready 最终打包、QA 或整理后的交付目录时，才继续执行后续包装检查步骤。

简而言之，`v1.27` 让 RH100 和 Amazon 批量生图任务更适合在 Codex 里稳定跑完并快速汇报：前台等待更短，断流影响更小，结果展示也更贴近实际使用习惯。

### v1.26

`v1.26` 发布了 `RH100` 的稳定批量执行和成本汇总升级，并以当前大写 `RH100/` 目录作为仓库里的唯一最新 RH100 skill：

- `RH100/scripts/rh100.py` 默认改为提交即返回，只有显式加 `--wait` 才进行前台短轮询，避免单任务调用长时间占用 Codex 会话。
- `RH100/scripts/rh100_batch.py` 默认轮询窗口收紧到 60 秒，长任务通过同一个 `rh100_jobs.json` 继续 `poll`，不重复提交任务。
- 批量轮询会在窗口结束前安全退出并写入日志，减少长时间前台运行造成的流中断风险。
- 新增 `RH100_HTTP_TIMEOUT_SECONDS` 和 `RH100_DOWNLOAD_TIMEOUT_SECONDS` 环境变量，可分别调整 API 请求和下载超时。
- `RH100/scripts/rh100_batch.py` 新增 `wall_time`，根据最早提交时间和最晚完成时间计算真实等待耗时。
- 新增 `third_party_money` 汇总，读取 RunningHub 返回的 `usage.thirdPartyConsumeMoney`，避免 `consumeMoney` / `consumeCoins` 为空时漏报可用费用。
- 单任务日志的 `usage` 输出也会显示 `third_party_money`，便于排查每张图的实际消耗。
- 金额输出统一使用 ASCII 的 `CNY` 前缀，避免 Windows PowerShell/GBK 控制台打印 `¥` 时出现编码错误。
- RH100 最终报告规则升级：必须报告墙钟生成时间、接口 `taskCostTime`、`consumeMoney`、`consumeCoins`，以及 `thirdPartyConsumeMoney` 汇总；当主金额字段为 `N/A` 时，也保留第三方金额这个可用成本信号。
- `amazon-recolor` 删除 T8Star / `gpt-image-2-all` / NewAPI 路由说明，避免继续把已停用路线作为默认或备选；外部批量路线改为按显式 RunningHub/RH100 请求触发。
- 仓库中不再保留或发布小写 `rh100` 入口；以后以 `RH100/` 为最新版本和同步对象。

简而言之，`v1.26` 让 RH100 更适合在 Codex 里做高并发图生图：短前台、可恢复、可追踪，最终汇报能稳定写成“总时长多少、共消耗多少钱”。

### v1.25

`v1.25` 清理了个人 skills 仓库中不再需要的 NewAPI、ZZ gpt-image-2 和通用 RunningHub 辅助 skill：

- 删除 `new-api-rim-gpt-image-2-only-1k`。
- 删除 `NEWAPI-TEST`。
- 删除 `runninghub-generic-i2i`。
- 删除 `runninghub-generic-t2i`。
- 删除 `runninghub-openapi`。
- 删除 `zz-gpt-image2-i2i`。
- 删除 `zz-gpt-image2-T2I`。
- 同步从 `.gitignore` 白名单移除这些目录，避免后续重新被仓库跟踪。

简而言之，`v1.25` 精简仓库，只保留当前仍在使用的个人 skills，减少无用文件和重复工具链。

### v1.24

`v1.24` 新增并发布了 `RH100` skill，用于 RunningHub 企业级 `rhart-image-n-g31-flash/image-to-image` 批量图生图工作流：

- 将 `RH100/` 加入仓库白名单，纳入个人 skills 同步和版本管理。
- 新增前台单任务脚本 `RH100/scripts/rh100.py`，支持本地图片上传、任务提交、轮询和结果下载。
- 新增静默批量脚本 `RH100/scripts/rh100_batch.py`，支持多图、多变体、高并发提交，保存 `rh100_jobs.json`，可断点续查和下载。
- 批量脚本默认减少终端刷屏，避免 Codex 会话流在高并发任务中被长 URL 和频繁状态输出冲断。
- 任务结束后汇总状态、累计用时、消耗金额和消耗 coins；接口返回空值时显示 `N/A`。
- 明确 `instanceType` 计费和机型选择：Lite 省略参数、Standard 使用 `default`、Plus 使用 `plus`。
- 所有脚本均改为通过 `RUNNINGHUB_API_KEY` 环境变量或显式 `--api-key` 获取密钥，不提交测试 Key。
- 更新 `sync-skills-git` 说明：以后说“发布”即表示更新 README、提交推送、创建并推送版本 Tag、创建 GitHub Release 的完整发布流程。

简而言之，`v1.24` 把 RH100 高并发改色/图生图流程做成可同步、可恢复、低刷屏的个人 skill，并把“发布”这个口令固定为完整版本发布流程。

### v1.23

`v1.23` 更新了 `runninghub-openapi` 的下游调用说明，把本次实测通过的 RunningHub 双参考图 image-to-image 工作流写成固定用法：

- 明确 image-to-image 修图/重生成时，第一张图作为构图和排版主参考，后续图片作为结构、颜色或风格参考。
- 要求下游 skill 显式传入 `aspectRatio` 和 `resolution` 参数，例如 `aspectRatio=1:1`、`resolution=2k`，避免电商方图被接口默认值影响。
- 强化任务完成证据：成功后应向用户报告 `TASK_ID:`、`OUTPUT_FILE:`、`COST:` 和 `ELAPSED:`。
- 本次已用 `rhart-image-n-g31-flash/image-to-image` 完成双图参考重生成实测，输出 `2048x2048` 方图，并成功回传费用和耗时。

简而言之，`v1.23` 让 `runninghub-openapi` 更适合被其他电商图片 skill 复用：能稳定表达多参考图、固定比例分辨率，并保留可追踪的任务结果。

### v1.22

`v1.22` 修正并强化了 `amazon-recolor-v1.03` 的 T8Star 改色执行链路，让默认行为和实测结果保持一致：

- 默认模型统一改回已实测稳定的 `gpt-image-2-all`，包括 `SKILL.md`、agent 元数据和内置 runner。
- API key 只读取 `T8STAR_API_KEY` 或显式 `-ApiKey` 参数，不再读取 `NEWAPI_API_KEY`，避免变量名混淆。
- 新增可随 skill 分发的 `amazon-recolor/scripts/run_amazon_recolor_gptimage2.ps1`，替代依赖用户桌面私有路径的本地脚本。
- 新 runner 默认接口为 `https://ai.t8star.org/v1`、模型为 `gpt-image-2-all`，`-ApiKey` 默认留空；如果没有环境变量，会在运行时提示输入 key。
- 参考图目录从固定 `颜色\N.jpg` 改为可配置 `-ReferenceDir`，也支持直接传 `-ReferencePaths`。
- 未指定 `-OutputDir` 时，在当前运行目录创建颜色名文件夹，例如 `brown`，不再强绑到源图目录。
- 已用 `1+1` 图片编辑任务完成连通测试，`gpt-image-2-all` 成功返回并保存改色结果。

简而言之，`v1.22` 把 Amazon 改色 runner 做成可分发、可配置、不含密钥的版本，并把默认模型恢复为 `gpt-image-2-all`。

### v1.21

`v1.21` 发布了 `amazon-recolor-v1.03`，把 Amazon 改色批处理从“只按编号跑图”升级为更贴近实际工作流的版本：

- 新增 `+M` 简写规则：例如 `+1` 会复用上一批源图和源图数量，只替换新的颜色/材质参考图。
- 明确要求先用视觉/AI 判断参考图里的产品颜色，再把英文颜色名传给本地 runner。
- 未指定输出目录时，默认用颜色英文命名文件夹，例如 `gray`、`blue`、`brown`，不再用参考图编号命名。
- 本地 runner 示例支持传入 `-SourceDir`、显式 `-ReferencePaths`、`-ColorName` 和 `-TargetFinish`，适配参考图编号不连续或用户单独追加参考图的场景。
- `amazon-recolor/scripts/run-gpt-image2-recolor.ps1` 支持 `+M` 解析，并在生成结束后输出 `ELAPSED_SECONDS` 和 `ELAPSED`。
- 最终汇报要求包含生成耗时，方便比较不同批次和不同颜色的生成效率。

简而言之，`v1.21` 让 Amazon 改色流程支持“继续上一批换一个颜色参考图”，并自动用 AI 判断的颜色名管理输出目录和耗时结果。

### v1.20

`v1.20` 发布了 `amazon-recolor-v1.02`，把 Amazon 改色套图里的 `N+M` 规则固定成可执行契约：

- `N+M` 中 `N` 代表前 N 张源图，也是本次生成并发数。
- `M` 代表最后 M 张颜色/材质参考图，只用于参考产品颜色和材质，不复制构图、背景或角度。
- 默认 T8Star 路线更新为 `gpt-image-2`，按源图比例选择合法输出尺寸，减少方图强制裁切。
- 新增 `amazon-recolor/scripts/run-gpt-image2-recolor.ps1`，可直接传入 `-Count "N+M"`、图片路径数组和输出目录批量并发改色。
- runner 默认并发为 `N`，硬上限 10；例如 `8+1` 会并发 8 张，`10+2` 会并发 10 张。
- 发布版脚本保留 `-ApiKey` 参数和 `T8STAR_API_KEY` / `NEWAPI_API_KEY` 环境变量读取，不把真实密钥提交到仓库。

简而言之，`v1.20` 让 Amazon 改色从“理解 N+M”升级成“按 N+M 自动分源图、分参考图、按 N 并发生成”的稳定流程。

### v1.19

`v1.19` 发布了 `amazon-recolor-v1.01`，把 Amazon 改色 workflow 的默认生图路线切到已经实测可用的 `gpt-image-2-all`：

- `amazon-recolor` 的内部 skill 名称更新为 `amazon-recolor-v1.01`，显示名更新为 `Amazon Recolor v1.01`。
- 默认生图路线改为 T8Star OpenAI-compatible API，模型固定为 `gpt-image-2-all`。
- 默认尺寸固定为 `1254x1254`、`1:1`，适配 Amazon 方图改色输出。
- 默认最多 10 张源图并行处理，方便 `7+1`、`9+2`、`10+2` 等套图改色任务批量生成。
- 保留显式覆盖规则：只有用户明确要求内置 `imagegen` 或 RunningHub 时才切换路线。

简而言之，`v1.19` 让 Amazon 改色 skill 进入 `v1.01`，默认使用 `gpt-image-2-all` 进行 10 并行方图生图。

### v1.18

`v1.18` 同时发布了 `amazon-images-reviews` 的父/子 ASIN 采集升级，并补充说明 `baokuan-tupian` 已作为个人 skill 白名单项保存在仓库中：

- `amazon-images-reviews` 新增 Parent ASIN / Variant Workflow，可用父 ASIN 文件夹承载多个子 ASIN。
- 每个子 ASIN 会独立生成 `main-images`、`aplus-images` 和评论 Excel，避免不同颜色或变体素材混在一起。
- `collect_asin_package.py` 新增 `--parent-asin` 和可重复传入的 `--child-asin` 参数，用于批量采集已知子 ASIN。
- 图片下载增加对 `IncompleteRead`、`RemoteDisconnected` 和单张图片失败的容错，降低 Amazon 图片偶发断连导致整批中断的概率。
- `baokuan-tupian` 已明确保留在 `.gitignore` 白名单中，仓库会同步 `baokuan-tupian/SKILL.md` 和 `baokuan-tupian/agents/openai.yaml`，方便在 GitHub 页面和跨设备同步时直接看到。

简而言之，`v1.18` 让 Amazon 变体资料包采集更稳、更清晰，也把“爆款图片”skill 的仓库可见性写进版本说明。

### v1.17

`v1.17` 进一步强化了 `sync-skills-git` 的发布硬规则，专门防止“只上传文件夹、但忘记 README / Tag / Release”的情况：

- 明确用户说 `同步`、`推送`、`上传`、`提交 skill` 时，都必须按完整发布流程执行。
- 新增 Mandatory Publish Checklist，要求提交文件、更新 README、创建 Tag、推送 Tag、创建 Release、填写 Release 更新说明全部完成。
- 明确写入“Tag 不等于 Release”，只推 Tag 不算完成。
- Push Workflow 中把更新 `README.md` 放到 staging 前，要求说明哪个 skill 改了、实际效果是什么。
- Release 正文必须包含有用更新说明，不能是空白或默认占位内容。

简而言之，`v1.17` 把你要求的“上传 skill 时必须带版本和更新说明”写成硬性检查清单。

### v1.16

`v1.16` 是版本说明补丁，补齐了 GitHub README 和 Release 页面里缺失的 `v1.14` / `v1.15` 更新内容：

- README 新增 `v1.14` 的 `NEWAPI-TEST` 说明。
- README 新增 `v1.15` 的 `sync-skills-git` 发布流程修复说明。
- 更新 `v1.14` 和 `v1.15` 的 GitHub Release 正文。
- 新建 `v1.16` Release，记录这次文档补丁。

简而言之，`v1.16` 修复“有 Tag / Release，但主页看不到更新内容”的问题。

### v1.15

`v1.15` 更新了 `sync-skills-git` 的同步发布流程，防止只推送代码但漏掉版本发布：

- 明确 `同步` 必须完成 commit、push、创建并推送 Tag、创建 GitHub Release 的完整流程。
- 当本地仓库太脏、需要改用临时干净 clone 推送时，也必须补齐 Tag 和 Release，不能只推 `main`。
- 拉取覆盖前必须先列出远端 Tags，让用户选择具体版本后再覆盖本地。
- 脚本支持 `-TagName`、`-ListTags`、`-ReleaseTitle`、`-ReleaseNotes`，方便指定版本和发布说明。
- 如果 GitHub Release 创建失败，必须明确报告是缺少 `gh`、`GH_TOKEN` 或 `GITHUB_TOKEN` 等阻塞原因。

简而言之，`v1.15` 把“同步后必须发布版本说明”写进规则和脚本，避免再出现只有 Tag 没有 Release 的情况。

### v1.14

`v1.14` 新增了 `NEWAPI-TEST` skill，用于测试 NewAPI key 能访问哪些模型：

- 默认测试地址为 `http://64.186.244.43:12001/v1`，API key 由用户每次临时提供，不写入仓库。
- 自动拉取 `/models` 模型列表，并逐个测试 `/responses` 是否可用于新版 Codex。
- 额外测试 `/chat/completions`，列出“普通可连通并能返回内容”的模型。
- 输出两张表：Codex 可用模型表，以及普通连通可返回模型表。
- 适合快速判断某个分组 key 是否能配置到 Codex，或者只能用于 Chat Completions 客户端。

简而言之，`v1.14` 把 NewAPI 模型连通性和 Codex 兼容性检测做成了可复用 skill。

### v1.13

`v1.13` 新增了 `故事板` skill，用于把产品图片或产品概念整理成 15 秒 6 宫格广告故事板提示词：

- 默认输出中文版和英文版各一套完整故事板提示词。
- 固定 15 秒短视频节奏，6 个分镜面板，每格包含画面、镜头、画面文字和转场。
- 保留产品概念、整体情绪、目标人群、色彩、灯光、材质重点和底部时间轴。
- 适合根据用户图片生成品牌广告感的商业 storyboard，不再只输出简单时间表。

简而言之，`v1.13` 把“15 秒 6 宫格中英文广告故事板”做成可复用 skill。

### v1.12

`v1.12` 更新了 `amazon-images-reviews` 的用户可见进度回复规则：

- 当触发 `Amazon Images + Reviews` skill 时，第一句进度回复结尾固定追加 `👌月婷请稍等⏳`。
- 该规则用于让 ASIN 采集任务开始时的提示语保持一致。

简而言之，`v1.12` 增加了 Amazon 图片与评论采集 skill 的固定开场提示。

### v1.11

`v1.11` 修正了 `amazon-images-reviews` 的 A+ 图片筛选规则：

- 明确 A+ 只保留横向大图，宽度必须大于 `1000px`。
- 将典型 A+ 尺寸 `1460x600` 写入 skill 规则。
- 脚本按图片真实尺寸过滤，排除小图、缩略图、图标和方图。
- 新增图片下载重试，降低 Amazon 图片偶发 SSL 断连导致采集中断的概率。

简而言之，`v1.11` 把 A+ 下载规则收紧为“只要横向大图，不要小图和方图”。

### v1.10

`v1.10` 升级了 `amazon-images-reviews` 的 ASIN 一键采集能力：

- 支持用户只提供 ASIN，即可在桌面创建同名文件夹。
- 新增 `collect_asin_package.py`，自动下载当前变体主图到 `main-images`。
- 自动提取并下载 A+ / Enhanced Brand Content 图片到 `aplus-images`。
- 集成 SellerSprite MCP 评论拉取，导出完整评论 Excel 到 `<ASIN>-reviews.xlsx`。
- 生成 `<ASIN>-manifest.json`，记录主图、A+ 图片、评论文件、数量和错误信息。
- 保留旧的 `extract_amazon.py`，用于只下载主图或嵌入式评论的轻量场景。

简而言之，`v1.10` 让 Amazon ASIN 采集从“单项图片下载”升级为“主图 + A+ + 评论 Excel”的桌面资料包。

### v1.09

`v1.09` 将 README 更新要求写入 `sync-skills-git` 的同步规则：

- 明确规定更新 skill、同步规则或仓库行为并发布版本时，必须同步更新 `README.md` 的版本说明。
- 只有在用户明确要求不更新 README 时，才可以跳过版本说明。
- Push 流程中新增 README 检查步骤，要求在 staging 前补齐下一版 `v1.xx` 的更新内容。

简而言之，`v1.09` 让“同步时 README 必须说明更新内容”成为固定规则。

### v1.08

`v1.08` 补齐了近期版本的 README 说明：

- 补写 `v1.05` 的 Amazon 主图和 A+ 图片提取能力说明。
- 补写 `v1.06` 的同步脚本增强和误上传问题说明。
- 补写 `v1.07` 的个人仓库边界修复说明。

简而言之，`v1.08` 修复了 release 已发布但 README 没解释更新内容的问题。

### v1.07

`v1.07` 修正了 `v1.06` 的同步范围问题，让仓库重新回到“只保存个人自建 skill”的边界：

- 从 Git 跟踪中移除了误上传的 OMX / 系统类 skill，例如 `analyze`、`team`、`creator-image2ppt` 等。
- 保留本地这些 skill 文件，不删除本机可用能力，只是不再纳入 `ghostltx/codex-skills` 仓库。
- 恢复 `.gitignore` 白名单，只保留个人仓库需要同步的 skill。
- 修正 `sync-skills-git` 规则：普通“同步”不再自动扫描所有包含 `SKILL.md` 的本地目录并加入白名单。
- 保留 `sync-skills-git` 的版本发布改进：默认使用递增的 `v1.xx` Tag，并可用 Git Credential Manager 凭据创建 Release。

简而言之，`v1.07` 是一次边界修复：仓库只同步个人 skill，不同步安装进本机的系统/OMX skill。

### v1.06

`v1.06` 尝试增强同步流程，但同步范围过宽：

- 修改 `sync-skills-git`，让默认同步使用 `v1.xx` 递增版本 Tag，而不是时间戳 Tag。
- 增加使用 Git Credential Manager 凭据创建 GitHub Release 的能力，解决没有 `gh` 或环境变量 token 时无法创建 Release 的问题。
- 误把所有本地包含 `SKILL.md` 的 ignored 目录自动加入 `.gitignore` 白名单，导致一批非个人 skill 被上传到仓库。

简而言之，`v1.06` 的版本发布方向是对的，但自动白名单规则过宽，已在 `v1.07` 修正。

### v1.05

`v1.05` 增加了 Amazon 产品图片提取相关能力，并补齐同步仓库中缺失的个人 skill：

- 新增 `amazon-images-reviews` skill。
- 支持从 Amazon 商品链接提取当前变体主图。
- 支持从页面 A+ 内容区域提取大尺寸 `premium-aplus` 图片。
- 明确 A+ 过滤规则：优先 `id="aplus"` 容器，保留 `premium-aplus` 大图，排除 `brand-story` / `apm-brand-story`。
- 要求产品图片目录只保存最终图片；manifest、链接表等中间文件如果必须生成，应放入临时目录。

简而言之，`v1.05` 让仓库包含 Amazon 主图和 A+ 图片提取 workflow。

### v1.04

`v1.04` 将仓库 README 改为中文，并补齐历史版本说明的中文描述：

- 将仓库标题、简介和版本说明整体中文化。
- 中文化 `v1.03`、`v1.01`、`v1.0` 的历史版本说明。
- 保留必要的英文技术名词、模型名、平台名和脚本参数，例如 `Codex`、`GitHub`、`Tag`、`Release`、`-TagName`、`GH_TOKEN`。
- 该版本只调整文档展示，不改变任何 skill 行为或同步脚本逻辑。

简而言之，`v1.04` 让仓库主页 README 更适合中文阅读，同时保留技术名称的准确性。

### v1.03

`v1.03` 升级了个人 skills 同步流程，重点是加入版本化发布能力：

- 上传/同步时会创建版本 Tag、推送到 GitHub，并基于该 Tag 创建 GitHub Release。
- 下载/拉取时会先列出远端 Tag，并要求选择一个 Tag 版本后，再覆盖本地已跟踪的 skill 文件。
- 新增脚本参数：
  - `-TagName`：指定明确的版本 Tag。
  - `-ListTags`：列出远端 Tag，便于选择下载版本。
  - `-ReleaseTitle` 和 `-ReleaseNotes`：设置 GitHub Release 的标题和说明。
- 创建 Release 时优先使用 `gh`；如果本机没有 `gh`，则通过 `GH_TOKEN` 或 `GITHUB_TOKEN` 调用 GitHub API。
- 按 Tag 拉取时使用隔离的远端 Tag 引用，避免本地旧 Tag 与远端同名 Tag 冲突导致无法选择版本。

简而言之，`v1.03` 让 skills 同步具备版本意识：上传会变成带 Tag 的 Release，下载会变成明确选择版本后的恢复。

### v1.01

`v1.01` 基于 `v1.0`，包含一次更新提交：

- 提交：`cb3b57c` - `Update personal skills for v1.01`
- 变更文件：
  - `amazon-plus-1.0/SKILL.md`
  - `fantui/SKILL.md`
- Diff 规模：
  - `41` 行新增
  - `12` 行删除

#### amazon-plus-1.0

- 将生图路由从两种模式扩展为四种模式：
  - `A` = 内置 Image Gen
  - `B` = RunningHub RH-GPT-IMAGE-2-I2I
  - `C` = ZZ gpt-image-2 / T8Star
  - `D` = RunningHub GPT Image 2 Official Stable
- 增加对 `ZZ gpt-image-2` / `T8Star` 的明确支持。
- 增加对 RunningHub GPT Image 2 Official Stable 的明确支持。
- 更新分辨率路由规则：
  - `1K` 路由到模式 A
  - `2K` 默认路由到模式 B，除非明确选择模式 D
  - `4K` 路由到模式 D
  - `ZZ`、`gpt-image-2` 或 `T8Star` 路由到模式 C

#### fantui

- 将详情页图片默认比例从 `3:4` 改为 `1:1`。
- 新增必填的 `【亚马逊5大点】` 区块。
- 要求 10 屏详情页方案回应并视觉化亚马逊五点描述。
- 强化线稿约束措辞，要求提示词保留产品轮廓、比例和物理体积。

简而言之，`v1.01` 改进了 Amazon 图片生成在多供应商之间的路由，并让 Fantui 输出更适配 Amazon 方图和五点描述逻辑。

### v1.0

`v1.0` 是 `v1.01` 更新之前的基线上传版本。


