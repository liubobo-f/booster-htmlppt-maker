# -*- coding: utf-8 -*-
"""把图片目录下的图 base64 内嵌进 HTML，实现单文件自包含。
用法：
  python embed_images.py <html路径> <图片目录>
会替换两类引用为 data URI：
  1) <img src=".../文件名.jpg">
  2) background-image: url(.../文件名.jpg)   （CSS 内）
按「文件名」匹配，因此 HTML 里写相对路径或绝对路径均可，只要 basename 对上即可。
注意：中文文件名在 HTML 里需为未做 URL 编码的原始写法。
"""
import sys, os, re, base64

def main():
    if len(sys.argv) < 3:
        print("用法: python embed_images.py <html路径> <图片目录>"); return
    html_path = sys.argv[1]
    img_dir = sys.argv[2].rstrip("/\\")
    s = open(html_path, encoding="utf-8").read()

    b64map = {}
    for fn in os.listdir(img_dir):
        if fn.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".gif")):
            ext = fn.lower().rsplit(".", 1)[-1]
            mime = "image/jpeg" if ext in ("jpg", "jpeg") else f"image/{ext}"
            with open(os.path.join(img_dir, fn), "rb") as f:
                b64map[fn] = f"data:{mime};base64," + base64.b64encode(f.read()).decode()

    def repl(m):
        fn = os.path.basename(m.group(2))
        if fn in b64map:
            return m.group(1) + b64map[fn] + m.group(3)
        return m.group(0)

    s2, n1 = re.subn(r'(src=["\'])([^"\']+?\.(?:png|jpe?g|webp|gif))(["\'])', repl, s, flags=re.I)
    s3, n2 = re.subn(r'(url\(["\']?)([^"\'\)]+?\.(?:png|jpe?g|webp|gif))(["\']?\))', repl, s2, flags=re.I)

    open(html_path, "w", encoding="utf-8").write(s3)
    print(f"内嵌完成：共 {len(b64map)} 张图；img src 替换 {n1} 处，background url 替换 {n2} 处")
    print(f"新 HTML 大小: {os.path.getsize(html_path)/1024/1024:.2f} MB")

if __name__ == "__main__":
    main()
