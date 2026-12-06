# codex-image-gen

让 Codex 能生图的脚本：调用 H API 图片生成接口。

## 一句话部署

在 Codex 里说：

> 去 https://github.com/lonny-chat/codex-image-gen 克隆下来，按 AGENTS.md 把生图脚本部署好，key 我随后给你。

## 手动用法

1. 在 H API 建一把绑定 image生图 分组的 key。
2. 设置环境变量：`[Environment]::SetEnvironmentVariable("HAPI_IMAGE_API_KEY", "你的key", "User")`
3. `python gen_image.py "一只柴犬在雪地里奔跑" -o dog.png`

默认模型 gpt-image-2.6-flare-2k（约 ¥0.08/张）；更高画质加 `--model gpt-image-2.6-sunburst`（约 ¥0.18/张）。
