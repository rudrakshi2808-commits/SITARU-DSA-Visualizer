import unittest
from algorithms.linear_search import linear_search
from algorithms.binary_search import binary_search
from algorithms.bubble_sort import bubble_sort

class TestAlgorithms(unittest.TestCase):
    def test_searches(self):
        self.assertEqual(linear_search([4, 8, 2], 8), 1)
        self.assertEqual(linear_search([4, 8, 2], 9), -1)
        self.assertEqual(binary_search([1, 3, 5, 7, 9], 7), 3)
        self.assertEqual(binary_search([1, 3, 5, 7, 9], 4), -1)

    def test_bubble_sort(self):
        original = [5, 1, 4, 2]
        self.assertEqual(bubble_sort(original), [1, 2, 4, 5])
        self.assertEqual(original, [5, 1, 4, 2])

if __name__ == "__main__":
    unittest.main()
