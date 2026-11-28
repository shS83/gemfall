import unittest
from swap_rules import creates_match


class SwapRulesTests(unittest.TestCase):
    def test_horizontal_match(self):
        board = [[1, 2, 1], [3, 1, 4], [2, 3, 4]]
        self.assertTrue(creates_match(board, (0, 1), (1, 1), 8))
        self.assertEqual(board[0], [1, 2, 1])

    def test_vertical_match(self):
        self.assertTrue(creates_match([[1, 3, 2], [2, 1, 3], [1, 4, 2]],
                                      (1, 0), (1, 1), 8))

    def test_no_match(self):
        self.assertFalse(creates_match([[0, 1, 2], [1, 2, 0], [2, 0, 1]],
                                       (0, 0), (0, 1), 8))

    def test_diagonal_swap_preserved(self):
        self.assertTrue(creates_match([[1, 2, 1], [1, 3, 4], [2, 4, 3]],
                                      (0, 1), (1, 0), 8))

    def test_unrelated_match_does_not_validate_swap(self):
        self.assertFalse(creates_match([[1, 1, 1], [2, 3, 4], [4, 2, 3]],
                                       (2, 0), (2, 1), 8))

    def test_same_type_and_distant_swaps_rejected(self):
        board = [[1, 1, 2], [3, 4, 5], [2, 3, 4]]
        self.assertFalse(creates_match(board, (0, 0), (0, 1), 8))
        self.assertFalse(creates_match(board, (0, 0), (2, 2), 8))


if __name__ == "__main__":
    unittest.main()
