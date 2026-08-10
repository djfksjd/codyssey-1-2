"""개별 퀴즈를 표현하는 클래스."""


class Quiz:
    """문제, 네 개의 선택지, 정답 번호를 관리한다."""

    CHOICE_COUNT = 4

    def __init__(self, question, choices, answer):
        question = str(question).strip()
        if not isinstance(choices, (list, tuple)):
            raise ValueError("선택지는 리스트 또는 튜플이어야 합니다.")
        choices = [str(choice).strip() for choice in choices]

        if not question:
            raise ValueError("문제는 비어 있을 수 없습니다.")
        if len(choices) != self.CHOICE_COUNT:
            raise ValueError("선택지는 정확히 4개여야 합니다.")
        if any(not choice for choice in choices):
            raise ValueError("선택지는 비어 있을 수 없습니다.")
        if (
            isinstance(answer, bool)
            or not isinstance(answer, int)
            or not 1 <= answer <= self.CHOICE_COUNT
        ):
            raise ValueError("정답 번호는 1부터 4 사이의 정수여야 합니다.")

        self.question = question
        self.choices = choices
        self.answer = answer

    def display(self, number=None):
        """터미널에 문제와 선택지를 출력한다."""
        if number is not None:
            print(f"[문제 {number}]")
        print(self.question)
        print()
        for index, choice in enumerate(self.choices, start=1):
            print(f"{index}. {choice}")

    def is_correct(self, selected_answer):
        """사용자가 고른 번호가 정답인지 알려 준다."""
        return selected_answer == self.answer

    def to_dict(self):
        """JSON으로 저장할 수 있는 딕셔너리로 바꾼다."""
        return {
            "question": self.question,
            "choices": self.choices,
            "answer": self.answer,
        }

    @classmethod
    def from_dict(cls, data):
        """딕셔너리에 저장된 값으로 Quiz 객체를 만든다."""
        if not isinstance(data, dict):
            raise ValueError("퀴즈 데이터는 딕셔너리여야 합니다.")
        return cls(data["question"], data["choices"], data["answer"])
