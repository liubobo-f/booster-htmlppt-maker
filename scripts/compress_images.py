# -*- coding: utf-8 -*-
"""批量压缩课件图片：最长边缩到 <=max、JPEG q=quality、PNG 转 JPG。
用法：
  python compress_images.py <图片目录> [--max 1280] [--quality 82] [--strip 0.07]
  --strip 0.07 : 裁掉底部 7%（用于去 AI 生图底部水印条）
注意：PNG/WebP 转 JPG 后原文件会被删除（转 JPG 覆盖语义）。
"""
import sys, os, time, argparse
from PIL import Image

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("imgdir")
    ap.add_argument("--max", type=int, default=1280)
    ap.add_argument("--quality", type=int, default=82)
    ap.add_argument("--strip", type=float, default=0.0)
    args = ap.parse_args()

    files = [f for f in os.listdir(args.imgdir)
             if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".bmp"))]
    if not files:
        print("目录下没有图片"); return

    for fn in files:
        p = os.path.join(args.imgdir, fn)
        try:
            im = Image.open(p)
            if im.mode in ("RGBA", "P", "LA"):
                im = im.convert("RGB")
            w, h = im.size
            if args.strip:
                im = im.crop((0, 0, w, int(h * (1 - args.strip))))
                w, h = im.size
            if max(w, h) > args.max:
                r = args.max / max(w, h)
                im = im.resize((int(w * r), int(h * r)), Image.LANCZOS)

            out = os.path.splitext(p)[0] + ".jpg"
            tmp = out + ".tmp"
            # OneDrive 等同步目录可能瞬时占用，重试
            for attempt in range(5):
                try:
                    im.save(tmp, "JPEG", quality=args.quality, optimize=True, progressive=True)
                    os.replace(tmp, out)
                    break
                except PermissionError:
                    time.sleep(1)
            else:
                print(f"FAIL {fn} (占用)"); continue

            if out.lower() != p.lower():  # 扩展名变了，删原文件
                try:
                    os.remove(p)
                except OSError:
                    pass
            print(f"OK {fn} -> {os.path.basename(out)} ({os.path.getsize(out)//1024}KB)")
        except Exception as e:
            print(f"FAIL {fn}: {e!r}")

if __name__ == "__main__":
    main()
