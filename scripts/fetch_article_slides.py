#!/usr/bin/env python3
"""从图片型公众号文章批量抓取 PPT 截图并落盘。

微信图片型文章的版式信息全在图里，正文文本通常不足 200 字。
本脚本同时尝试 data-src 与 cdn_url 两条取图路径，按 MD5 去重后保存。

用法:
    python fetch_article_slides.py <url> <输出目录> [--min-height 240]

示例:
    python fetch_article_slides.py https://mp.weixin.qq.com/s/xxxx ./refs/art1
"""

import argparse
import hashlib
import os
import re
import sys
import urllib.request

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
        "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
    ),
    "Referer": "https://mp.weixin.qq.com/",
    "Accept-Language": "zh-CN,zh;q=0.9",
}


def fetch_html(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="ignore")


def extract_meta(html):
    """取标题与正文文本长度，用于判断文章类型。"""
    title = re.findall(r'<meta property="og:title" content="([^"]*)"', html)
    body = re.search(r'id="js_content"[^>]*>(.*?)</div>\s*<script', html, re.S)
    text = ""
    if body:
        text = re.sub(r"<[^>]+>", "", body.group(1))
        text = re.sub(r"\s+", "", text)
    return (title[0] if title else ""), len(text)


def extract_image_urls(html):
    """两条路径合并取图：正文 data-src 优先，图集 cdn_url 补齐。"""
    urls = []

    # 路径 1：正文内图
    urls += re.findall(r'data-src=[\'"](https?://mmbiz\.qpic\.cn/[^\'"]+)[\'"]', html)

    # 路径 2：图集配置（图片型文章主路径）
    urls += re.findall(r'cdn_url\s*:\s*[\'"](https?://mmbiz\.qpic\.cn/[^\'"]+)[\'"]', html)

    # 路径 3：部分模板把图片放在 picture_page_info_list 的 JSON 里
    block = re.search(r"var picture_page_info_list\s*=\s*(\[.*?\]);", html, re.S)
    if block:
        urls += re.findall(r'cdn_url\s*:\s*[\'"](https?://mmbiz\.qpic\.cn/[^\'"]+)[\'"]', block.group(1))

    cleaned, seen = [], set()
    for u in urls:
        u = u.replace("http://", "https://").replace(r"\x26amp;", "&").replace("&amp;", "&").replace(r"\/", "/")
        if u not in seen:
            seen.add(u)
            cleaned.append(u)
    return cleaned


def image_ext(url):
    if "wx_fmt=png" in url or "mmbiz_png" in url:
        return "png"
    if "wx_fmt=gif" in url or "mmbiz_gif" in url:
        return "gif"
    return "jpg"


def download(urls, outdir, min_height):
    os.makedirs(outdir, exist_ok=True)
    saved, seen_hash, skipped = [], set(), 0

    for idx, url in enumerate(urls):
        ext = image_ext(url)
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = resp.read()
        except Exception as exc:  # noqa: BLE001
            print(f"  [跳过] 下载失败 {url[:70]}... ({exc})")
            skipped += 1
            continue

        digest = hashlib.md5(data).hexdigest()
        if digest in seen_hash:
            skipped += 1
            continue
        seen_hash.add(digest)

        # 过滤掉公众号页脚广告条等超窄图
        height = probe_height(data, ext)
        if height and height < min_height:
            print(f"  [过滤] 高度 {height}px 过小，判定为装饰图")
            skipped += 1
            continue

        path = os.path.join(outdir, f"img_{idx:02d}.{ext}")
        with open(path, "wb") as fh:
            fh.write(data)
        saved.append((path, height))
        print(f"  [保存] {os.path.basename(path)}  {height or '?'}px  {len(data) // 1024}KB")

    return saved, skipped


def probe_height(data, ext):
    """不依赖 PIL，直接读文件头拿高度。"""
    try:
        if ext == "png" and data[:8] == b"\x89PNG\r\n\x1a\n":
            return int.from_bytes(data[20:24], "big")
        if data[:2] == b"\xff\xd8":
            i = 2
            while i < len(data) - 9:
                if data[i] != 0xFF:
                    i += 1
                    continue
                marker = data[i + 1]
                if marker in (0xC0, 0xC1, 0xC2):
                    return int.from_bytes(data[i + 5:i + 7], "big")
                if marker in (0xD8, 0xD9, 0x01) or 0xD0 <= marker <= 0xD7:
                    i += 2
                else:
                    i += 2 + int.from_bytes(data[i + 2:i + 4], "big")
    except Exception:  # noqa: BLE001
        return 0
    return 0


def main():
    parser = argparse.ArgumentParser(description="抓取图片型公众号文章中的 PPT 截图")
    parser.add_argument("url", help="文章链接")
    parser.add_argument("outdir", help="输出目录")
    parser.add_argument("--min-height", type=int, default=240, help="最小高度阈值，低于此值视为装饰图（默认 240）")
    args = parser.parse_args()

    print(f"抓取：{args.url}")
    html = fetch_html(args.url)

    title, text_len = extract_meta(html)
    print(f"标题：{title or '(未取到)'}")
    print(f"正文文本量：{text_len} 字", end="")
    if text_len < 200:
        print("  → 判定为【图片型文章】，版式信息全在图里")
    else:
        print("  → 图文型文章，文字与图片一起读")

    urls = extract_image_urls(html)
    print(f"发现候选图片 {len(urls)} 张\n")

    saved, skipped = download(urls, args.outdir, args.min_height)
    print(f"\n完成：保存 {len(saved)} 张，跳过 {skipped} 张 → {os.path.abspath(args.outdir)}")

    if saved:
        print("\n下一步：拼成核对大图一次性判读")
        print(f"  python contact_sheet.py \"{args.outdir}\" \"{args.outdir}/sheet.jpg\" --cols 3")


if __name__ == "__main__":
    sys.exit(main())
