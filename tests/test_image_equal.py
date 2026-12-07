from unittest import TestCase

from PIL import Image

from unity_sprite_fullrect_replacer_core import image_equal


class ImageEqualTests(TestCase):
    def test_rgb_changes_with_unchanged_alpha(self):
        for channel in range(3):
            for alpha in (0, 127, 255):
                with self.subTest(channel=channel, alpha=alpha):
                    before = Image.new("RGBA", (2, 2), (11, 22, 33, alpha))
                    after = before.copy()
                    pixel = list(after.getpixel((1, 1)))
                    pixel[channel] += 1
                    after.putpixel((1, 1), tuple(pixel))
                    self.assertFalse(image_equal(before, after))

    def test_alpha_only_change(self):
        before = Image.new("RGBA", (2, 2), (11, 22, 33, 255))
        after = before.copy()
        after.putpixel((1, 1), (11, 22, 33, 127))
        self.assertFalse(image_equal(before, after))

    def test_identical_pixels(self):
        before = Image.new("RGBA", (2, 2), (11, 22, 33, 255))
        self.assertTrue(image_equal(before, before.copy()))

    def test_different_size(self):
        before = Image.new("RGBA", (2, 2))
        after = Image.new("RGBA", (2, 1))
        self.assertFalse(image_equal(before, after))
