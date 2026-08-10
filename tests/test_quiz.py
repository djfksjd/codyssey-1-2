"""Quiz 클래스 단위 테스트."""

import unittest

from quiz import Quiz


class QuizTest(unittest.TestCase):
    def setUp(self):
        self.quiz = Quiz("테스트 문제", ["하나", "둘", "셋", "넷"], 2)

    def test_answer_check(self):
        self.assertTrue(self.quiz.is_correct(2))
        self.assertFalse(self.quiz.is_correct(1))

    def test_dictionary_round_trip(self):
        restored_quiz = Quiz.from_dict(self.quiz.to_dict())
        self.assertEqual(restored_quiz.question, "테스트 문제")
        self.assertEqual(restored_quiz.choices, ["하나", "둘", "셋", "넷"])
        self.assertEqual(restored_quiz.answer, 2)

    def test_requires_four_choices(self):
        with self.assertRaises(ValueError):
            Quiz("문제", ["하나", "둘"], 1)

    def test_rejects_answer_outside_range(self):
        with self.assertRaises(ValueError):
            Quiz("문제", ["하나", "둘", "셋", "넷"], 5)

    def test_rejects_wrong_data_types(self):
        with self.assertRaises(ValueError):
            Quiz("문제", "하나둘셋넷", 1)
        with self.assertRaises(ValueError):
            Quiz("문제", ["하나", "둘", "셋", "넷"], True)


if __name__ == "__main__":
    unittest.main()
