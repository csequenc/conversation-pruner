import unittest

import main


class HistoryTests(unittest.TestCase):
    def setUp(self):
        main.messages = ["a", "b", "c"]
        main.backup = None

    def test_duplicate_and_later_turn(self):
        main.prune([1, 1])
        self.assertEqual(main.messages, ["a", "c"])
        main.messages.append("d")
        main.undo()
        self.assertEqual(main.messages, ["a", "b", "c", "d"])

    def test_invalid_edit_is_atomic(self):
        main.prune([0, 3])
        self.assertEqual(main.messages, ["a", "b", "c"])
        self.assertIsNone(main.backup)
