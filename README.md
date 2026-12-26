# 短视频选题与剪辑 · Shorts from Example

**木一万 / MuYiOne**　·　中文 Skill　·　适用于 Codex

给 AI 一条参考片，再给一个新选题。先拆开头、证据和切镜，再用你自己的口播与录屏剪出一条竖屏短片。

[查看 SKILL.md](./SKILL.md) · [六个工具的官方入口](./TOOLS.md) · [下载 Skill 和工具清单（ZIP）](https://github.com/MuYiOne/flow-video-remake/archive/refs/heads/shorts-from-example.zip)

## 从这里开始

下载后解压，将含有 `SKILL.md` 的文件夹改名为 `shorts-from-example`，放到项目的 `.agents/skills/` 下。也可以直接把 [SKILL.md](./SKILL.md) 交给 AI，按文档执行。

**只有参考片时**

> 用 $shorts-from-example 看这条参考片，找出第一处证据和三个关键切点。把选题换成「用一张商品图做旋转展示」，给我 30 秒中文口播和需要补录的画面。

**已有素材时**

> 用 $shorts-from-example 把我的口播和录屏剪成 9:16 预览。删掉重录和口误，保留自然换气，讲到功能时切到对应操作。另存字幕和时间线。

## 六个工具，按需选用

| 用途 | 入口 |
| --- | --- |
| 频道表现与选题 | [vidIQ MCP](https://vidiq.com/mcp/) |
| 动态图形 | [HyperFrames](https://github.com/heygen-com/hyperframes) |
| 剪辑与导出 | [FFmpeg](https://ffmpeg.org/download.html) |
| 获取获授权素材 | [yt-dlp](https://github.com/yt-dlp/yt-dlp) |
| 三维演示 | [Blender](https://www.blender.org/download/) |
| 语音转写 | [ElevenLabs](https://elevenlabs.io/speech-to-text) |

做选题和脚本无需装齐工具。渲染需要可执行命令的环境及本地素材，部分在线服务需要账号或付费。当前版本通过 Skill 格式校验，尚未完成全流程成片测试。

根据 Matt Wolfe 公开分享的选题与剪辑方法独立整理，增加中文口播模板、时间线和验收步骤。仅使用自有或获授权的素材。