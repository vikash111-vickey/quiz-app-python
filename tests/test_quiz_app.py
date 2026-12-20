
import unittest
import tempfile
from pathlib import Path

from src import quiz_app as module


class TestQuizApp(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_file = module.DATA_FILE
        module.DATA_FILE = Path(self.temp_dir.name) / "questions.json"

        self.sample_questions = [
            {
                "id": 1,
                "question": "Which language is used in AI?",
                "options": {
                    "A": "HTML",
                    "B": "Python",
                    "C": "CSS",
                    "D": "XML"
                },
                "answer": "B"
            },
            {
                "id": 2,
                "question": "What does CPU stand for?",
                "options": {
                    "A": "Central Processing Unit",
                    "B": "Computer Personal Unit",
                    "C": "Central Program Utility",
                    "D": "Control Processing User"
                },
                "answer": "A"
            }
        ]

        import json

        with open(module.DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(self.sample_questions, file)

        self.quiz = module.QuizApp()

    def tearDown(self):
        module.DATA_FILE = self.original_file
        self.temp_dir.cleanup()

    def test_load_questions(self):
        self.assertEqual(len(self.quiz.questions), 2)

    def test_validate_questions(self):
        self.assertTrue(self.quiz.validate_questions())

    def test_calculate_perfect_score(self):
        score = self.quiz.calculate_score(["B", "A"])
        self.assertEqual(score, 2)

    def test_calculate_partial_score(self):
        score = self.quiz.calculate_score(["B", "C"])
        self.assertEqual(score, 1)

    def test_calculate_zero_score(self):
        score = self.quiz.calculate_score(["C", "D"])
        self.assertEqual(score, 0)

    def test_invalid_question_answer(self):
        self.quiz.questions[0]["answer"] = "X"
        self.assertFalse(self.quiz.validate_questions())

    def test_empty_question_bank(self):
        self.quiz.questions = []
        self.assertFalse(self.quiz.validate_questions())

    def test_run_quiz(self):
        from unittest.mock import patch
        from io import StringIO
        from contextlib import redirect_stdout

        with patch("builtins.input", side_effect=["B", "A"]):
            with redirect_stdout(StringIO()):
                result = self.quiz.run_quiz()

        self.assertEqual(result["score"], 2)
        self.assertEqual(result["total"], 2)
        self.assertEqual(result["percentage"], 100.0)


if __name__ == "__main__":
    unittest.main()
