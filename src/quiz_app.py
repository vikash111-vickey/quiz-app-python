
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "questions.json"


class QuizApp:
    """A multiple-choice quiz application."""

    def __init__(self):
        self.questions = self.load_questions()

    def load_questions(self):
        """Load questions from the JSON file."""

        if not DATA_FILE.exists():
            print("Question bank not found.")
            return []

        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                questions = json.load(file)

            if not isinstance(questions, list):
                print("Invalid question bank format.")
                return []

            return questions

        except json.JSONDecodeError:
            print("Question bank contains invalid JSON.")
            return []

    def validate_questions(self):
        """Check whether questions have the required fields."""

        if not self.questions:
            return False

        for question in self.questions:
            if not isinstance(question, dict):
                return False

            options = question.get("options")
            if not isinstance(options, dict):
                return False

            if not isinstance(question.get("question"), str):
                return False

            if not question["question"].strip():
                return False

            if not isinstance(question.get("id"), int):
                return False

            if set(options.keys()) != {"A", "B", "C", "D"}:
                return False

            if not all(
                isinstance(value, str) and value.strip()
                for value in options.values()
            ):
                return False

            answer = question.get("answer")
            if answer not in {"A", "B", "C", "D"}:
                return False

        return True

    def calculate_score(self, user_answers):
        """Calculate the number of correct answers."""

        score = 0

        for index, question in enumerate(self.questions):
            if user_answers[index] == question["answer"]:
                score += 1

        return score

    def show_questions(self):
        """Display all available questions."""

        print("\n========== QUESTION BANK ==========")

        if not self.questions:
            print("No questions available.")
            return

        for question in self.questions:
            print(f"\n{question['id']}. {question['question']}")

            for key, value in question["options"].items():
                print(f"   {key}. {value}")

    def run_quiz(self):
        """Start the quiz and calculate the result."""

        if not self.validate_questions():
            print("Cannot start quiz. Question bank is empty or invalid.")
            return None

        user_answers = []

        print("\n========== QUIZ STARTED ==========")

        for index, question in enumerate(self.questions, start=1):

            print(f"\nQuestion {index}/{len(self.questions)}")
            print(question["question"])

            for key, value in question["options"].items():
                print(f"{key}. {value}")

            while True:
                answer = input(
                    "Enter your answer (A/B/C/D): "
                ).strip().upper()

                if answer in {"A", "B", "C", "D"}:
                    break

                print("Invalid choice. Please enter A, B, C or D.")

            user_answers.append(answer)

        score = self.calculate_score(user_answers)
        total = len(self.questions)
        percentage = (score / total) * 100

        print("\n========== QUIZ RESULT ==========")
        print(f"Total Questions : {total}")
        print(f"Correct Answers : {score}")
        print(f"Wrong Answers   : {total - score}")
        print(f"Final Score     : {score}/{total}")
        print(f"Percentage      : {percentage:.2f}%")

        print("\n========== ANSWER REVIEW ==========")

        for index, question in enumerate(self.questions):
            correct = question["answer"]
            selected = user_answers[index]

            print(f"\n{question['question']}")
            print(f"Your Answer   : {selected}")
            print(f"Correct Answer: {correct}")

            if selected == correct:
                print("Result: Correct!")
            else:
                print("Result: Incorrect.")

        print("\nThank you for participating!")

        return {
            "score": score,
            "total": total,
            "percentage": percentage
        }


def main():

    quiz = QuizApp()

    while True:

        print("\n========== QUIZ APPLICATION ==========")
        print("1. Start Quiz")
        print("2. View Question Bank")
        print("3. Exit")
        print("======================================")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            quiz.run_quiz()

        elif choice == "2":
            quiz.show_questions()

        elif choice == "3":
            print("Thank you for using Quiz Application!")
            break

        else:
            print("Invalid choice. Please select 1-3.")


if __name__ == "__main__":
    main()
