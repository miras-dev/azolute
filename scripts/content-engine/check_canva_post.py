#!/usr/bin/env python3
"""Check a Content Engine post picture made by Canva and served by the Media Server.

Usage:
  python3 scripts/content-engine/check_canva_post.py URL [--size 1080x1350]

Passes (prints PASS, exit 0) only when the URL returns a JPEG (Instagram
publishes JPEG only) of exactly that size whose pixels are not all one colour.
Otherwise prints the first check that fails as "FAIL: ..." and exits 1.
"""
import argparse
import io
import sys
import urllib.error
import urllib.request

from PIL import Image, ImageStat

MIN_STDDEV = 10


def check_image(body, size):
    """Return None if the picture passes, else the reason it fails."""
    try:
        img = Image.open(io.BytesIO(body))
        img.load()
    except Exception as err:
        return f'not an image: {err}'
    if img.format != 'JPEG':
        return f'format is {img.format}, expected JPEG'
    if img.size != tuple(size):
        return f'size is {img.size[0]}x{img.size[1]}, expected {size[0]}x{size[1]}'
    if ImageStat.Stat(img.convert('L')).stddev[0] <= MIN_STDDEV:
        return 'the picture is blank (all one colour)'
    return None


def parse_size(text):
    w, h = text.lower().split('x')
    return int(w), int(h)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('url')
    parser.add_argument('--size', type=parse_size, default=(1080, 1350))
    args = parser.parse_args()
    try:
        with urllib.request.urlopen(args.url, timeout=30) as resp:
            body = resp.read()
    except urllib.error.HTTPError as err:
        print(f'FAIL: HTTP {err.code}')
        return 1
    except urllib.error.URLError as err:
        print(f'FAIL: could not fetch: {err.reason}')
        return 1
    problem = check_image(body, args.size)
    if problem:
        print(f'FAIL: {problem}')
        return 1
    print('PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
