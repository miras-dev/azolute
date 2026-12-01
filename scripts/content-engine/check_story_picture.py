#!/usr/bin/env python3
"""Check a Content Engine story picture served by the Media Server.

Usage:
  python3 scripts/content-engine/check_story_picture.py URL --pic-height 1080|1350 [--bg '#07070d']

Passes (exit 0) only when the URL returns a JPEG of exactly 1080x1920, the
post picture sits where the Story Picture workflow puts it (its centre is not
the background colour), and the top-left and bottom-left corners are the
background colour. Prints the first check that fails and exits 1 otherwise.
"""
import argparse
import io
import sys
import urllib.error
import urllib.request

from PIL import Image

TOLERANCE = 12


def hex_to_rgb(value):
    value = value.lstrip('#')
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))


def close(a, b):
    return all(abs(x - y) <= TOLERANCE for x, y in zip(a, b))


def picture_top(pic_height):
    return 120 if pic_height > 1080 else 200


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('url')
    parser.add_argument('--pic-height', type=int, choices=(1080, 1350), required=True)
    parser.add_argument('--bg', default='#07070d')
    args = parser.parse_args()

    try:
        with urllib.request.urlopen(args.url, timeout=30) as resp:
            body = resp.read()
            ctype = resp.headers.get('Content-Type', '')
    except urllib.error.HTTPError as err:
        print(f'FAIL: HTTP {err.code} from the Media Server')
        return 1

    try:
        img = Image.open(io.BytesIO(body))
    except Exception as err:  # not an image at all
        print(f'FAIL: not an image ({ctype}): {err}')
        return 1
    if img.format != 'JPEG':
        print(f'FAIL: format is {img.format}, expected JPEG')
        return 1
    if img.size != (1080, 1920):
        print(f'FAIL: size is {img.size[0]}x{img.size[1]}, expected 1080x1920')
        return 1

    rgb = img.convert('RGB')
    bg = hex_to_rgb(args.bg)
    for point in ((20, 20), (20, 1900)):
        if not close(rgb.getpixel(point), bg):
            print(f'FAIL: pixel {point} is {rgb.getpixel(point)}, expected the background {bg}')
            return 1
    centre = (540, picture_top(args.pic_height) + args.pic_height // 2 + 100)
    if close(rgb.getpixel(centre), bg):
        print(f'FAIL: pixel {centre} is the background colour; the post picture is missing or misplaced')
        return 1

    print(f'PASS: 1080x1920 JPEG, background {args.bg}, picture in place ({len(body)} bytes)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
