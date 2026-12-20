# MG Pop ｜把一句标题、一段长文做成动态插图

两个可运行的本地案例，横屏 1920×1080，60 FPS，H.264 + AAC。下方是低帧率无声预览。下载运行后可听完整配乐。

| 2 秒 · Muse + 剪辑 | 6 秒 · X 长文转短视频 |
|---|---|
| ![彩带变成剪辑时间线](assets/title.webp) | ![长文变成多平台短视频](assets/story.webp) |
| 120 帧 · 合成节拍 | 360 帧 · Funk A 配乐和 9 个动作音效 |

[下载完整分支 ZIP](https://github.com/2603108757-cell/flow-video-remake/archive/refs/heads/mg-pop.zip) · [技能说明](SKILL.md) · [音乐出处](assets/CREDITS.md)

## 1. 两种用法

**直接试跑**。解压后进入能看见 SKILL.md、scripts 和 assets 的文件夹，在这里打开终端。按下文安装依赖，运行案例。无需模型、账号或付费 API。

**交给 Agent**。将整个文件夹命名为 mg-pop，放进项目的 .agents/skills/ 下，保留所有子目录。也可在新项目根目录运行下列命令。目标路径应为空。

~~~bash
git clone --depth 1 --single-branch --branch mg-pop https://github.com/2603108757-cell/flow-video-remake.git .agents/skills/mg-pop
~~~

在支持该目录的 Codex 会话中调用 $mg-pop。其他工具可以直接要求 Agent 阅读路径下的 SKILL.md。只下载 mg-pop 分支。主分支是另一个项目。

> 用 $mg-pop 做一版 6 秒 MG 动画。先把下面这段文字提炼成五个视觉事件，保留事实和关键数字，生成完整 JSON。沿用 A 版 Funk 音轨。检查六格预览后输出 MP4 和配置。如果我的主题不适用默认手机和时钟，在工作副本里修改图形。文案附在本条消息后。

脚本负责本地绘制和编码，Agent 负责读文章、写短句和修改场景。直接运行脚本不会自动理解整篇文章。Agent 自身的额度取决于使用环境。

## 2. 准备运行环境

建议 Python 3.11 或 3.12。安装带 libx264 和 AAC 的 [FFmpeg](https://ffmpeg.org/download.html)，确保 ffmpeg 和 ffprobe 都在 PATH 中。首次安装 Pillow 和 NumPy 需要网络，装好后两个案例都能离线渲染。

Windows PowerShell 在本目录执行。若用上面的克隆命令，先进入 .agents/skills/mg-pop。

~~~powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
ffmpeg -version
ffprobe -version
.\.venv\Scripts\python.exe scripts/render.py title --out Muse.mp4
.\.venv\Scripts\python.exe scripts/render.py story --out Article-A.mp4
~~~

macOS 或 Linux 在同一目录执行。Ubuntu 可安装 ffmpeg、fonts-noto-cjk、fonts-dejavu-core 和 python3-venv。

~~~bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/render.py title --out Muse.mp4
python scripts/render.py story --out Article-A.mp4
~~~

以下统一写 python。Windows 请替换为 .\.venv\Scripts\python.exe。输出写入当前目录，已有同名文件会被保护，重跑请更换文件名。

## 3. 案例一 · Muse + 剪辑

提示词可直接复制。

> 用 $mg-pop 的 title 模式做「Muse + 剪辑」。开场用彩色隧道拉出一条带子，变成无限符号，接着拉直成剪辑轨道。播放头切开轨道，露出标题。保留 2 秒节奏和原版声音。

先用默认设置。修改时复制 [title.json](assets/title.json) 到工作目录，保存为 my-title.json。试试下面的组合。

~~~json
{"left":"AI","right":"创作"}
~~~

~~~bash
python scripts/render.py title --config my-title.json --preview --out title-check.jpg
python scripts/render.py title --config my-title.json --out my-title.mp4
~~~

建议左侧 2–5 个拉丁字母、右侧 2–3 个汉字。加号固定。字数相差太大时字形会被压缩。标题主题变化较大时，让 Agent 调整 scripts/title.py 中的 path、配色和分割事件。改 JSON 只换文字。

## 4. 案例二 · X 长文转短视频，默认 A 版

示例输入是创作者介绍自己的开源工具，称自己只需和 Agent 聊 20 分钟，就能把 X 长文改成适合其他平台的短视频。20 分钟指对话投入，开源状态来自示例文案。MG Pop 本身不代发内容。

| 秒数（约） | 提炼信息 | 画面与声音 |
|---|---|---|
| 0–1.1 | 一篇 X 长文 | 文字行逐条写入，收成彩条 |
| 1.1–2.6 | 和 Agent 聊 20 分钟 | 时钟中出现机器人，扫过三分之一圈 |
| 2.6–3.6 | 自动剪成短视频 | 竖屏播放器弹出，播放键落位 |
| 3.6–4.7 | 多平台分发 | 手机沿彩带向两侧展开，两声轻响分居左右 |
| 4.7–6 | Skill 已开源 | 同心圆转场，主标题落版 |

用 [story.json](assets/story.json) 复跑。只传部分字段会沿用案例默认值，发布前务必检查全部九行文案和角标。

~~~json
{"badge":"X","intro":["一篇","X 长文"],"chat":["跟 Agent 聊","20 分钟"],"video":["自动剪成","短视频"],"share":"多平台分发","tag":"长文转短视频","end":"Skill 已开源"}
~~~

另存为 my-story.json，替换成你的内容。badge 最多两个字符，intro、chat、video 各有两行，建议每行 2–6 个汉字，其余是单行短句。文本越长字号越小。请勿把示例里的开源声明和时间套用到不相关的产品。

~~~bash
python scripts/render.py story --config my-story.json --preview --out story-check.jpg
python scripts/render.py story --config my-story.json --out my-story.mp4
~~~

## 5. 声音和验收

story 复用 A 版最终混音，播放原始 AAC 音轨。音乐采用 josefpres 的 Disco Funk 120 BPM，搭配气泡和掠过音效，目标响度 −16 LUFS。原测试由 [Add Sound](https://github.com/Mxx0b10/claude-add-sound-skill) 混音。[cues.json](assets/cues.json) 记录原始编排，供改编参考。无需安装 Add Sound，包里提供混音成品，不含它的完整搜索器和分轨库。

替换整条音轨时用下面的命令。请提供有使用权的音乐，长度至少 6 秒。脚本从开头截取，不会为新曲重新卡点或保留原音效。title 也支持同一个参数。

~~~bash
python scripts/render.py story --audio music.wav --out alternate.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration alternate.mp4
~~~

看不到中文时，设置 CJK 指向含中文字形的字体文件，CJK_INDEX 指定字体集合的序号，LATIN 指向粗体西文字体。Windows 默认微软雅黑和 Arial，Linux 默认 Noto Sans CJK 与 DejaVu Sans。不同系统字形会略有差异。Linux 已实测，Windows 和 macOS 提供兼容路径，未逐平台验证。

代码按 [MIT](LICENSE) 发布。音频原材料及作者见 [CREDITS.md](assets/CREDITS.md)。演示标题中的品牌仅用于说明案例。
