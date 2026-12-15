#!/usr/bin/env python3
"""Cut a near-black studio background out of a portrait and save a transparent PNG.

Dark hair and dark clothes stay. Only background connected to the top edge and the
upper part of the left and right edges is removed, so a black shirt that touches
the bottom is kept.
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter


def remove_dark_background(image, threshold=6, side_ratio=0.75):
    rgb = image.convert("RGB")
    luma = rgb.convert("L")
    width, height = luma.size
    background = luma.point(lambda value: 255 if value <= threshold else 0)
    seeds = [(x, 0) for x in range(width)]
    seeds += [(0, y) for y in range(int(height * side_ratio))]
    seeds += [(width - 1, y) for y in range(int(height * side_ratio))]
    for seed in seeds:
        if background.getpixel(seed) == 255:
            ImageDraw.floodfill(background, seed, 128)
    mask = background.point(lambda value: 0 if value == 128 else 255)
    mask = mask.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(5))
    mask = mask.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MedianFilter(9))
    out = rgb.convert("RGBA")
    out.putalpha(mask)
    return out


def main():
    if len(sys.argv) != 3:
        sys.exit("usage: python scripts/prepare_portrait.py <photo> <output.png>")
    source, dest = Path(sys.argv[1]), Path(sys.argv[2])
    portrait = remove_dark_background(Image.open(source))
    if portrait.getchannel("A").getbbox() is None:
        sys.exit("the whole image was treated as background; use a lighter photo or skip this step")
    dest.parent.mkdir(parents=True, exist_ok=True)
    portrait.save(dest)
    print(dest)


if __name__ == "__main__":
    main()
