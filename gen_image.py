#!/usr/bin/env python3
# Codex 生图脚本（H API image生图分组）
# 用法：
#   1. 在 H API 建一把绑定 image生图 分组的 key
#   2. 设置环境变量：setx HAPI_IMAGE_API_KEY "你的key"（重启终端/软件后生效）
#   3. python gen_image.py "一只柴犬在雪地里奔跑" -o dog.png
# 默认模型 gpt-image-2.6-flare-2k（最新一代、2k 分辨率，约 ¥0.08/张，性价比最高）；
# 想更高画质用 gpt-image-2.6-sunburst（全分辨率，约 ¥0.18/张），改 --model 即可。
import argparse, base64, json, os, sys, urllib.error, urllib.request

API_URL = "https://image.hapiopen.cc/v1/images/generations"


def main():
    p = argparse.ArgumentParser(description="H API 生图")
    p.add_argument("prompt", help="生图提示词")
    p.add_argument("-o", "--output", default="output.png", help="保存路径，默认 output.png")
    p.add_argument("--model", default="gpt-image-2.6-flare-2k", help="模型，默认 gpt-image-2.6-flare-2k")
    p.add_argument("--size", default="1024x1024", help="尺寸，如 1024x1024、1536x1024")
    args = p.parse_args()

    key = os.environ.get("HAPI_IMAGE_API_KEY")
    if not key:
        print("没找到环境变量 HAPI_IMAGE_API_KEY，先设好再跑。")
        sys.exit(1)

    body = json.dumps({
        "model": args.model,
        "prompt": args.prompt,
        "n": 1,
        "size": args.size,
        "response_format": "b64_json",
    }).encode("utf-8")
    req = urllib.request.Request(API_URL, data=body, headers={
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
    }, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            data = json.load(r)
    except urllib.error.HTTPError as e:
        print("生图失败：", e.read().decode("utf-8", "ignore")[:500])
        sys.exit(1)

    item = data["data"][0]
    if "b64_json" in item:
        raw = base64.b64decode(item["b64_json"])
    else:
        with urllib.request.urlopen(item["url"], timeout=120) as r:
            raw = r.read()
    with open(args.output, "wb") as f:
        f.write(raw)
    print(f"已保存：{args.output}（{len(raw) / 1024:.0f} KB）")


if __name__ == "__main__":
    main()
