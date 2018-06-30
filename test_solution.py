import unittest

from solution import lower_bound


class ExampleTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(lower_bound([1, 3, 3, 7], 3), 1)

    def test_case_2(self):
        self.assertEqual(lower_bound([], 1), 0)
        self.assertEqual(lower_bound([1, 2], 3), 2)


if __name__ == "__main__":
    unittest.main()
