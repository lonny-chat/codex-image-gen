# 生图脚本

## 这是什么
gen_image.py：调用 H API 图片生成接口（image生图分组）的脚本，只用 Python 标准库，不用装依赖。

## 部署步骤（用户说部署时按顺序做）
1. 确认 Python 3 已安装。
2. 向用户要 H API 生图密钥（image生图分组，名字是 shengtu），设为用户环境变量：
   [Environment]::SetEnvironmentVariable("HAPI_IMAGE_API_KEY", "<用户粘贴的key>", "User")
   密钥由用户粘贴提供，绝不要自己编造，也不要把密钥写进任何文件。
3. 设好后完全退出 Codex（含托盘）再重开，让环境变量生效。
4. 测试：python gen_image.py "一只柴犬在雪地里奔跑" -o test.png，确认图片生成并保存成功。

## 使用规则
- 用户要求生成图片时，直接运行：python gen_image.py "提示词" -o 输出.png
- 不要用 SVG、HTML 画布或其他方式代替真正的 AI 生图。
- 默认模型 gpt-image-2.6-flare-2k（约 ¥0.08/张）；用户要更高画质时改 --model gpt-image-2.6-sunburst（约 ¥0.18/张）。
