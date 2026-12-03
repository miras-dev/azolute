"""Tests for check_canva_post.check_image.

Run: python3 -m unittest scripts/content-engine/test_check_canva_post.py -v
"""
import io
import os
import sys
import unittest

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_canva_post import check_image  # noqa: E402

SIZE = (1080, 1350)


def picture(size=SIZE, fmt='JPEG', two_colours=True):
    img = Image.new('RGB', size, (7, 7, 13))
    if two_colours:
        img.paste((124, 58, 237), (0, size[1] // 2, size[0], size[1]))
    buf = io.BytesIO()
    img.save(buf, fmt)
    return buf.getvalue()


class CheckImageTest(unittest.TestCase):
    def test_passes_a_varied_jpeg_of_the_right_size(self):
        self.assertIsNone(check_image(picture(), SIZE))

    def test_fails_a_png(self):
        self.assertIn('expected JPEG', check_image(picture(fmt='PNG'), SIZE))

    def test_fails_the_wrong_size(self):
        self.assertIn('expected 1080x1350', check_image(picture(size=(1080, 1080)), SIZE))

    def test_fails_a_blank_image(self):
        self.assertIn('blank', check_image(picture(two_colours=False), SIZE))

    def test_fails_bytes_that_are_not_an_image(self):
        self.assertIn('not an image', check_image(b'<html>', SIZE))


if __name__ == '__main__':
    unittest.main()
