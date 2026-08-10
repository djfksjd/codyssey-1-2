"""QuizGame의 파일 처리와 입력 검사 테스트."""

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from quiz_game import QuizGame


class QuizGameTest(unittest.TestCase):
    def make_game(self, state_path):
        with redirect_stdout(io.StringIO()):
            return QuizGame(state_path)

    def test_missing_file_creates_default_quizzes(self):
        with tempfile.TemporaryDirectory() as temp_directory:
            state_path = Path(temp_directory) / "state.json"
            game = self.make_game(state_path)

            self.assertEqual(len(game.quizzes), 5)
            self.assertIsNone(game.best_score)
            self.assertTrue(state_path.exists())

    def test_broken_file_recovers_with_defaults(self):
        with tempfile.TemporaryDirectory() as temp_directory:
            state_path = Path(temp_directory) / "state.json"
            state_path.write_text("{깨진 json", encoding="utf-8")
            game = self.make_game(state_path)

            self.assertEqual(len(game.quizzes), 5)
            saved_data = json.loads(state_path.read_text(encoding="utf-8"))
            self.assertEqual(len(saved_data["quizzes"]), 5)

    def test_score_is_kept_after_restart(self):
        with tempfile.TemporaryDirectory() as temp_directory:
            state_path = Path(temp_directory) / "state.json"
            game = self.make_game(state_path)
            game.best_score = {"score": 80, "correct": 4, "total": 5}
            game.save_state()

            loaded_game = self.make_game(state_path)
            self.assertEqual(
                loaded_game.best_score,
                {"score": 80, "correct": 4, "total": 5},
            )

    def test_number_input_retries_until_valid(self):
        entered_values = ["", "abc", "9", " 3 "]
        with patch("builtins.input", side_effect=entered_values):
            with redirect_stdout(io.StringIO()):
                selected = QuizGame.read_number("선택: ", 1, 5)
        self.assertEqual(selected, 3)

    def test_play_updates_best_score(self):
        with tempfile.TemporaryDirectory() as temp_directory:
            state_path = Path(temp_directory) / "state.json"
            game = self.make_game(state_path)
            answers = [str(quiz.answer) for quiz in game.quizzes]

            with patch("builtins.input", side_effect=answers):
                with redirect_stdout(io.StringIO()):
                    game.play_quizzes()

            self.assertEqual(game.best_score["score"], 100)
            self.assertEqual(game.best_score["correct"], 5)


if __name__ == "__main__":
    unittest.main()
