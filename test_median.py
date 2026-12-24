import unittest

from median import median


class MedianTests(unittest.TestCase):
    def test_empty_returns_none(self):
        self.assertIsNone(median([]))

    def test_single_element(self):
        self.assertEqual(median([5]), 5)

    def test_odd_length(self):
        self.assertEqual(median([3, 1, 2]), 2)

    def test_even_length_returns_upper_middle(self):
        # Preserves existing behavior: index len // 2 of the sorted list.
        self.assertEqual(median([4, 1, 3, 2]), 3)

    def test_unsorted_input(self):
        self.assertEqual(median([9, 1, 7, 3, 5]), 5)


if __name__ == "__main__":
    unittest.main()
