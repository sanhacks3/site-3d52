import unittest

from spread import spread


class SpreadTest(unittest.TestCase):
    def test_empty_list_returns_none(self):
        self.assertIsNone(spread([]))

    def test_single_item_returns_zero(self):
        self.assertEqual(spread([5]), 0)

    def test_multiple_items_returns_max_minus_min(self):
        self.assertEqual(spread([3, 9, 1, 4]), 8)

    def test_negative_and_float_items(self):
        self.assertEqual(spread([-2.5, 0, 7.5]), 10.0)


if __name__ == "__main__":
    unittest.main()
