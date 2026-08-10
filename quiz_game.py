"""축구선수 퀴즈 게임의 진행과 데이터 저장을 담당한다."""

import json
from pathlib import Path

from quiz import Quiz
from quiz_data import create_default_quizzes


class QuizGame:
    """퀴즈 목록과 최고 점수를 관리하는 게임 클래스."""

    def __init__(self, state_path=None):
        project_root = Path(__file__).resolve().parent
        self.state_path = Path(state_path) if state_path else project_root / "state.json"
        self.quizzes = []
        self.best_score = None
        self.load_state()

    def run(self):
        """메뉴 입력에 따라 기능을 실행하다가 안전하게 종료한다."""
        try:
            while True:
                self.show_menu()
                selected_menu = self.read_number("선택: ", 1, 5)

                if selected_menu == 1:
                    self.play_quizzes()
                elif selected_menu == 2:
                    self.add_quiz()
                elif selected_menu == 3:
                    self.list_quizzes()
                elif selected_menu == 4:
                    self.show_best_score()
                else:
                    self.save_state()
                    print("\n게임을 종료합니다. 다음에 또 만나요! 👋")
                    break
        except (KeyboardInterrupt, EOFError):
            print("\n\n⚠️ 입력이 중단되었습니다.")
            self.save_state()
            print("현재 상태를 저장하고 안전하게 종료합니다. 👋")

    @staticmethod
    def show_menu():
        """메인 메뉴를 출력한다."""
        print()
        print("=" * 40)
        print("        ⚽ 축구선수 퀴즈 게임 ⚽")
        print("=" * 40)
        print("1. 퀴즈 풀기")
        print("2. 퀴즈 추가")
        print("3. 퀴즈 목록")
        print("4. 점수 확인")
        print("5. 종료")
        print("=" * 40)

    @staticmethod
    def read_number(prompt, minimum, maximum):
        """정해진 범위의 숫자를 입력할 때까지 다시 묻는다."""
        while True:
            raw_value = input(prompt).strip()
            if not raw_value:
                print(
                    f"⚠️ 빈 값은 입력할 수 없습니다. "
                    f"{minimum}-{maximum} 사이의 숫자를 입력하세요."
                )
                continue
            try:
                number = int(raw_value)
            except ValueError:
                print(
                    f"⚠️ 잘못된 입력입니다. "
                    f"{minimum}-{maximum} 사이의 숫자를 입력하세요."
                )
                continue
            if minimum <= number <= maximum:
                return number
            print(
                f"⚠️ 범위를 벗어났습니다. "
                f"{minimum}-{maximum} 사이의 숫자를 입력하세요."
            )

    @staticmethod
    def read_text(prompt):
        """앞뒤 공백을 뺀 빈 문자열이 아닌 값을 입력받는다."""
        while True:
            value = input(prompt).strip()
            if value:
                return value
            print("⚠️ 빈 값은 입력할 수 없습니다. 내용을 입력하세요.")

    def play_quizzes(self):
        """저장된 모든 퀴즈를 차례로 출제하고 점수를 계산한다."""
        if not self.quizzes:
            print("⚠️ 등록된 퀴즈가 없습니다. 먼저 퀴즈를 추가해 주세요.")
            return

        total = len(self.quizzes)
        correct_count = 0
        print(f"\n📝 퀴즈를 시작합니다! (총 {total}문제)")

        for number, quiz in enumerate(self.quizzes, start=1):
            print("\n" + "-" * 40)
            quiz.display(number)
            selected = self.read_number("\n정답 입력: ", 1, 4)
            if quiz.is_correct(selected):
                correct_count += 1
                print("✅ 정답입니다!")
            else:
                correct_choice = quiz.choices[quiz.answer - 1]
                print(f"❌ 오답입니다. 정답은 {quiz.answer}번, {correct_choice}입니다.")

        score = round(correct_count / total * 100)
        print("\n" + "=" * 40)
        print(f"🏆 결과: {total}문제 중 {correct_count}문제 정답! ({score}점)")

        if self.best_score is None or score > self.best_score["score"]:
            self.best_score = {
                "score": score,
                "correct": correct_count,
                "total": total,
            }
            print("🎉 새로운 최고 점수입니다!")
            self.save_state()
        print("=" * 40)

    def add_quiz(self):
        """사용자에게 새 퀴즈 정보를 받아 파일에 저장한다."""
        print("\n📌 새로운 축구선수 퀴즈를 추가합니다.")
        question = self.read_text("\n문제를 입력하세요: ")
        choices = []
        for number in range(1, 5):
            choice = self.read_text(f"선택지 {number}: ")
            choices.append(choice)
        answer = self.read_number("정답 번호 (1-4): ", 1, 4)

        self.quizzes.append(Quiz(question, choices, answer))
        if self.save_state():
            print("\n✅ 퀴즈가 추가되고 저장되었습니다!")
        else:
            print("\n⚠️ 퀴즈는 추가되었지만 파일에는 저장하지 못했습니다.")

    def list_quizzes(self):
        """등록된 퀴즈의 번호와 문제를 보여 준다."""
        if not self.quizzes:
            print("\n⚠️ 등록된 퀴즈가 없습니다.")
            return

        print(f"\n📋 등록된 퀴즈 목록 (총 {len(self.quizzes)}개)")
        print("\n" + "-" * 40)
        for number, quiz in enumerate(self.quizzes, start=1):
            print(f"[{number}] {quiz.question}")
        print("-" * 40)

    def show_best_score(self):
        """지금까지 저장된 최고 점수를 보여 준다."""
        print()
        if self.best_score is None:
            print("🏆 아직 퀴즈를 푼 기록이 없습니다.")
            return

        print(
            f"🏆 최고 점수: {self.best_score['score']}점 "
            f"({self.best_score['total']}문제 중 "
            f"{self.best_score['correct']}문제 정답)"
        )

    def load_state(self):
        """state.json을 읽고, 읽을 수 없으면 기본 데이터로 복구한다."""
        try:
            with self.state_path.open("r", encoding="utf-8") as state_file:
                data = json.load(state_file)

            quiz_items = data["quizzes"]
            if not isinstance(quiz_items, list):
                raise ValueError("quizzes 값은 목록이어야 합니다.")

            loaded_quizzes = [Quiz.from_dict(item) for item in quiz_items]
            loaded_best_score = self._validate_best_score(data.get("best_score"))
            self.quizzes = loaded_quizzes
            self.best_score = loaded_best_score

            best_text = (
                f"최고점수 {self.best_score['score']}점"
                if self.best_score is not None
                else "최고점수 없음"
            )
            print(
                f"📂 저장된 데이터를 불러왔습니다. "
                f"(퀴즈 {len(self.quizzes)}개, {best_text})"
            )
        except FileNotFoundError:
            print("📂 저장 파일이 없어 기본 퀴즈로 시작합니다.")
            self._reset_to_defaults()
        except (json.JSONDecodeError, KeyError, TypeError, ValueError, OSError) as error:
            print(f"⚠️ 저장 파일을 읽을 수 없습니다: {error}")
            print("기본 퀴즈 데이터로 복구합니다.")
            self._reset_to_defaults()

    def save_state(self):
        """현재 퀴즈와 최고 점수를 UTF-8 JSON 파일로 저장한다."""
        data = {
            "quizzes": [quiz.to_dict() for quiz in self.quizzes],
            "best_score": self.best_score,
        }
        try:
            with self.state_path.open("w", encoding="utf-8") as state_file:
                json.dump(data, state_file, ensure_ascii=False, indent=4)
                state_file.write("\n")
            return True
        except OSError as error:
            print(f"⚠️ 데이터를 저장하지 못했습니다: {error}")
            return False

    def _reset_to_defaults(self):
        """게임 상태를 기본 퀴즈와 미플레이 상태로 되돌린다."""
        self.quizzes = create_default_quizzes()
        self.best_score = None
        self.save_state()

    @staticmethod
    def _validate_best_score(best_score):
        """저장된 최고 점수가 올바른 형태인지 확인한다."""
        if best_score is None:
            return None
        if not isinstance(best_score, dict):
            raise ValueError("best_score 값은 객체 또는 null이어야 합니다.")

        score = best_score.get("score")
        correct = best_score.get("correct")
        total = best_score.get("total")
        values = (score, correct, total)
        if any(isinstance(value, bool) or not isinstance(value, int) for value in values):
            raise ValueError("최고 점수 값은 정수여야 합니다.")
        if not 0 <= score <= 100 or total <= 0 or not 0 <= correct <= total:
            raise ValueError("최고 점수의 범위가 올바르지 않습니다.")
        return {"score": score, "correct": correct, "total": total}
