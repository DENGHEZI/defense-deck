#!/usr/bin/env python3
"""把多张 PPT 截图拼成带编号的核对大图，用于一次性判读版式。

逐张看图会消耗大量上下文；拼成一张带序号的图，一次就能读完配色、
页眉结构、版式骨架与最强识别符号。

依赖 Pillow。若报 ModuleNotFoundError，换用装了 PIL 的解释器
（如 C:/Python314/python 或某个虚拟环境的 python）。

用法:
    python contact_sheet.py <图片目录> <输出.jpg> [选项]

示例:
    # 竖版双页拼图（3:4）
    python contact_sheet.py ./refs/art1 ./refs/sheet_a.jpg --cols 3 --cell-w 760 --cell-h 1020

    # 横版单页（16:9）
    python contact_sheet.py ./refs/art2 ./refs/sheet_b.jpg --cols 3 --cell-w 900 --cell-h 540

    # 超过 9 张自动分批，每批一个文件
    python contact_sheet.py ./refs/art1 ./refs/sheet.jpg --split 6
"""

import argparse
import hashlib
import os
import sys

try:
    from PIL import Image, ImageDraw
except ModuleNotFoundError:
    sys.exit(
        "缺少 Pillow。请改用带 PIL 的解释器，例如：\n"
        "  C:/Python314/python contact_sheet.py ...\n"
        "或先安装：python -m pip install pillow"
    )

SUPPORTED = (".jpg", ".jpeg", ".png", ".webp", ".bmp")


def collect_images(folder):
    """收集图片并按 MD5 去重，保持文件名顺序。"""
    files = sorted(
        os.path.join(folder, f)
        for f in os.listdir(folder)
        if f.lower().endswith(SUPPORTED)
    )
    unique, seen = [], set()
    for path in files:
        with open(path, "rb") as fh:
            digest = hashlib.md5(fh.read()).hexdigest()
        if digest in seen:
            print(f"  [去重] 跳过重复图 {os.path.basename(path)}")
            continue
        seen.add(digest)
        unique.append(path)
    return unique


def build_sheet(paths, out_path, cols, cell_w, cell_h, label_offset):
    rows = (len(paths) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * cell_w, rows * cell_h), (235, 238, 242))
    draw = ImageDraw.Draw(canvas)

    for idx, path in enumerate(paths):
        row, col = divmod(idx, cols)
        try:
            img = Image.open(path).convert("RGB")
        except Exception as exc:  # noqa: BLE001
            print(f"  [跳过] 无法打开 {os.path.basename(path)}: {exc}")
            continue

        img.thumbnail((cell_w - 20, cell_h - label_offset - 16))
        x = col * cell_w + (cell_w - img.width) // 2
        y = row * cell_h + label_offset + (cell_h - label_offset - 16 - img.height) // 2
        canvas.paste(img, (x, y))
        draw.text(
            (col * cell_w + 10, row * cell_h + 6),
            f"[{idx}] {os.path.basename(path)}  {img.width}x{img.height}",
            fill=(15, 23, 42),
        )

    canvas.save(out_path, quality=88)
    print(f"  → {out_path}  ({len(paths)} 张, {cols} 列 × {rows} 行)")


def main():
    parser = argparse.ArgumentParser(description="拼接 PPT 截图核对大图")
    parser.add_argument("folder", help="图片目录")
    parser.add_argument("output", help="输出 jpg 路径")
    parser.add_argument("--cols", type=int, default=3, help="列数（默认 3）")
    parser.add_argument("--cell-w", type=int, default=820, help="单元格宽（默认 820）")
    parser.add_argument("--cell-h", type=int, default=1080, help="单元格高（默认 1080）")
    parser.add_argument("--label-offset", type=int, default=26, help="顶部标签留白（默认 26）")
    parser.add_argument(
        "--split",
        type=int,
        default=0,
        help="每张拼图最多放几张，超过则自动分批输出（0 表示不拆）",
    )
    args = parser.parse_args()

    paths = collect_images(args.folder)
    if not paths:
        sys.exit(f"目录内没有可用图片：{args.folder}")

    print(f"共 {len(paths)} 张唯一图片")

    if args.split and len(paths) > args.split:
        base, ext = os.path.splitext(args.output)
        batches = [paths[i:i + args.split] for i in range(0, len(paths), args.split)]
        for i, batch in enumerate(batches, start=1):
            build_sheet(batch, f"{base}_{i}{ext}", args.cols, args.cell_w, args.cell_h, args.label_offset)
        print(f"已拆分为 {len(batches)} 张拼图，逐张判读即可")
    else:
        build_sheet(paths, args.output, args.cols, args.cell_w, args.cell_h, args.label_offset)

    print("\n判读要点：配色 hex / 页眉结构 / 最强识别符号 / 版式骨架 / 细节纪律")


if __name__ == "__main__":
    sys.exit(main())
