# 축구선수 퀴즈 게임 학습 정리

이 문서는 완성된 코드를 제출하는 데서 끝내지 않고, **왜 이렇게 작성했는지 직접 설명하기 위한 복습 노트**입니다. 처음부터 전부 외우려고 하기보다 아래 순서로 공부하는 편이 좋습니다.

1. 프로그램을 실행해 메뉴를 한 번씩 사용한다.
2. `main.py`부터 시작해 연결되는 파일을 순서대로 읽는다.
3. 이 문서의 작은 예제를 직접 Python 터미널에서 실행한다.
4. 코드를 보지 않고 각 클래스의 역할을 말해 본다.
5. 마지막의 예상 질문에 자기 말로 답해 본다.

---

## 1. 프로그램 전체 흐름부터 이해하기

프로그램이 실행되는 순서는 다음과 같습니다.

```text
python3 main.py
    ↓
QuizGame 객체 생성
    ↓
state.json 불러오기
    ↓
메뉴 출력과 사용자 입력 반복
    ↓
선택한 기능 실행
    ↓
변경된 퀴즈나 최고 점수를 state.json에 저장
    ↓
5번 선택 또는 입력 중단 시 안전 종료
```

파일마다 맡은 역할도 다릅니다.

| 파일 | 맡은 역할 |
|---|---|
| `main.py` | 프로그램을 시작한다. |
| `quiz.py` | 문제 하나를 표현한다. |
| `quiz_data.py` | 첫 실행에 사용할 기본 문제를 만든다. |
| `quiz_game.py` | 메뉴와 게임 전체 흐름, 저장을 관리한다. |
| `state.json` | 프로그램이 끝난 뒤에도 남아야 하는 데이터를 보관한다. |

이처럼 역할별로 나누면 문제가 생겼을 때 살펴볼 위치가 분명해집니다. 예를 들어 정답 판정이 이상하면 `Quiz`, 메뉴 선택이 이상하면 `QuizGame`, 시작 자체가 안 되면 `main.py`부터 확인할 수 있습니다.

---

## 2. 변수는 값에 붙이는 이름이다

변수는 값을 저장해 두고 다시 사용하기 위한 이름입니다.

```python
total = 5
correct_count = 4
score = round(correct_count / total * 100)
```

- `total`에는 전체 문제 수 5가 들어 있습니다.
- `correct_count`에는 맞힌 문제 수 4가 들어 있습니다.
- `score`에는 계산 결과 80이 들어 있습니다.

변수가 없으면 숫자 5와 4가 무엇을 뜻하는지 매번 기억해야 합니다. 의미 있는 변수 이름을 쓰면 코드가 문장처럼 읽힙니다.

### 이름을 지을 때 기억할 점

- 이름만 보고 값의 뜻을 알 수 있게 작성합니다.
- Python에서는 보통 `correct_count`처럼 소문자와 밑줄을 사용합니다.
- `a`, `b`, `data1`처럼 뜻을 알기 어려운 이름은 짧은 계산이 아니면 피합니다.
- Python의 예약어인 `if`, `for`, `class` 등은 변수 이름으로 쓸 수 없습니다.

---

## 3. 이 프로젝트에 나온 기본 자료형

### `int`: 정수

소수점이 없는 숫자입니다.

```python
answer = 2
score = 80
```

사용자가 입력한 값은 처음에는 문자열이므로 `int()`로 바꿔야 계산이나 범위 비교를 할 수 있습니다.

```python
number = int("3")
```

`int("abc")`는 숫자로 바꿀 수 없으므로 `ValueError`가 발생합니다. 이 프로젝트는 그 오류를 `try/except`로 처리합니다.

### `str`: 문자열

글자를 저장합니다.

```python
question = "손흥민 선수가 대표하는 나라는?"
choice = "대한민국"
```

`input()`의 반환값도 항상 문자열입니다. 사용자가 `3`을 입력해도 실제 값은 `"3"`입니다.

### `bool`: 참과 거짓

`True` 또는 `False` 두 값만 가집니다.

```python
is_right = quiz.is_correct(2)
```

`is_correct()`는 선택한 번호와 정답 번호가 같으면 `True`, 다르면 `False`를 반환합니다. 조건문은 이 결과를 보고 정답과 오답 처리를 나눕니다.

### `list`: 순서가 있는 값의 모음

대괄호로 만들며, 여러 값을 순서대로 보관합니다.

```python
choices = ["대한민국", "일본", "중국", "호주"]
```

목록의 위치 번호인 인덱스는 0부터 시작합니다.

```python
choices[0]  # "대한민국"
choices[3]  # "호주"
```

퀴즈의 정답 번호는 사람이 보기 편하게 1부터 4까지 사용합니다. 따라서 정답 선택지에 접근할 때는 `quiz.answer - 1`을 사용합니다.

### `dict`: 키와 값을 짝지은 자료형

중괄호로 만들며, 위치 대신 이름으로 값을 찾습니다.

```python
best_score = {
    "score": 80,
    "correct": 4,
    "total": 5,
}
```

```python
best_score["score"]  # 80
```

JSON 객체와 Python 딕셔너리의 모양이 비슷하기 때문에 파일 저장에 편리합니다.

### `None`: 아직 값이 없음

게임을 한 번도 하지 않았다면 최고 점수가 없습니다.

```python
best_score = None
```

Python의 `None`은 JSON 파일에 저장될 때 `null`로 바뀝니다.

---

## 4. 조건문으로 상황에 따라 다르게 동작하기

조건문은 조건이 참인지 거짓인지에 따라 실행할 코드를 고릅니다.

```python
if selected_menu == 1:
    self.play_quizzes()
elif selected_menu == 2:
    self.add_quiz()
elif selected_menu == 3:
    self.list_quizzes()
elif selected_menu == 4:
    self.show_best_score()
else:
    print("게임을 종료합니다.")
```

- `if`: 첫 번째 조건을 검사합니다.
- `elif`: 앞 조건이 거짓일 때 다음 조건을 검사합니다.
- `else`: 앞의 어떤 조건에도 해당하지 않을 때 실행합니다.

빈 목록을 먼저 확인하는 코드도 조건문입니다.

```python
if not self.quizzes:
    print("등록된 퀴즈가 없습니다.")
    return
```

빈 리스트는 조건식에서 거짓으로 취급됩니다. `not`을 붙이면 `self.quizzes`가 비어 있을 때 참이 됩니다. `return`으로 메서드를 바로 끝내기 때문에 그 아래의 출제 코드는 실행되지 않습니다.

### 비교 연산자

| 연산자 | 뜻 | 예시 |
|---|---|---|
| `==` | 같다 | `answer == 2` |
| `!=` | 다르다 | `answer != 2` |
| `<` | 작다 | `score < 80` |
| `>` | 크다 | `score > 80` |
| `<=` | 작거나 같다 | `number <= 4` |
| `>=` | 크거나 같다 | `number >= 1` |

Python은 다음처럼 범위를 자연스럽게 표현할 수 있습니다.

```python
1 <= number <= 4
```

---

## 5. `for`와 `while` 반복문의 차이

### `for`: 반복할 대상이나 횟수를 알 때

퀴즈 목록에 있는 문제를 하나씩 꺼낼 때 사용합니다.

```python
for number, quiz in enumerate(self.quizzes, start=1):
    quiz.display(number)
```

`enumerate()`는 값과 번호를 함께 줍니다. `start=1`을 사용했기 때문에 화면의 문제 번호가 1부터 시작합니다.

선택지 네 개를 입력받을 때도 반복 횟수가 정해져 있으므로 `for`가 알맞습니다.

```python
for number in range(1, 5):
    choice = self.read_text(f"선택지 {number}: ")
    choices.append(choice)
```

`range(1, 5)`는 1, 2, 3, 4를 만들고 5는 포함하지 않습니다.

### `while`: 언제 끝날지 입력에 따라 달라질 때

메뉴는 사용자가 5번을 고를 때까지 계속 보여야 합니다.

```python
while True:
    self.show_menu()
    selected_menu = self.read_number("선택: ", 1, 5)
```

잘못된 입력이 몇 번 들어올지 미리 알 수 없으므로 숫자 입력 검사에도 `while True`를 사용합니다. 올바른 값이 들어오면 `return number`가 메서드를 끝냅니다.

### 선택 기준

- 목록의 모든 항목을 순회한다: `for`
- 정해진 횟수만큼 반복한다: `for`와 `range()`
- 특정 조건이 만족될 때까지 반복한다: `while`
- 무한 반복에는 반드시 `break`, `return`, 조건 변화처럼 빠져나올 방법이 있어야 합니다.

---

## 6. 함수와 메서드, 매개변수와 반환값

함수는 자주 쓰는 코드를 이름으로 묶은 것입니다.

```python
def main():
    game = QuizGame()
    game.run()
```

클래스 안에 정의한 함수는 **메서드**라고 부릅니다.

```python
def is_correct(self, selected_answer):
    return selected_answer == self.answer
```

- `selected_answer`는 메서드가 호출될 때 전달받는 **매개변수**입니다.
- `return` 뒤의 값은 호출한 곳으로 돌려주는 **반환값**입니다.

호출하는 쪽은 반환값을 조건문에서 사용합니다.

```python
if quiz.is_correct(selected):
    correct_count += 1
```

### 출력과 반환은 다르다

`print()`는 사람에게 화면으로 보여 줍니다. `return`은 프로그램의 다른 코드에 값을 전달합니다.

```python
def add(a, b):
    return a + b

result = add(2, 3)
print(result)
```

여기서 `add()`가 5를 반환하고, `print()`가 그 값을 화면에 보여 줍니다.

### 기본값이 있는 매개변수

```python
def __init__(self, state_path=None):
```

`QuizGame()`처럼 경로를 생략하면 `state_path`는 `None`입니다. 실제 프로그램은 프로젝트 루트의 `state.json`을 사용하고, 테스트에서는 임시 파일 경로를 넣을 수 있습니다. 덕분에 실제 저장 파일을 건드리지 않고 테스트할 수 있습니다.

---

## 7. 클래스와 객체

### 클래스란 무엇인가

클래스는 관련 있는 데이터와 기능을 하나로 묶는 설계도입니다. 객체는 그 설계도로 실제 만든 값입니다.

```python
quiz = Quiz(
    "박지성 선수가 뛰었던 잉글랜드 구단은?",
    ["첼시", "아스널", "리버풀", "맨체스터 유나이티드"],
    4,
)
```

여기서 `Quiz`는 클래스이고 `quiz`는 그 클래스로 만든 객체입니다.

### `__init__`의 역할

객체가 만들어질 때 처음 실행되는 특별한 메서드입니다.

```python
def __init__(self, question, choices, answer):
    self.question = question
    self.choices = choices
    self.answer = answer
```

전달받은 문제, 선택지, 정답을 객체 안에 저장합니다.

### `self`의 역할

`self`는 현재 메서드를 실행하고 있는 객체 자신을 가리킵니다.

```python
self.answer
```

이 값은 현재 퀴즈 객체의 정답입니다. 서로 다른 두 `Quiz` 객체는 각자 다른 `self.question`과 `self.answer`를 가질 수 있습니다.

메서드를 호출할 때는 `self`를 직접 넘기지 않습니다.

```python
quiz.is_correct(4)
```

Python이 `quiz` 객체를 `self` 자리에 자동으로 전달합니다.

### 속성과 메서드

- 속성: 객체가 기억하는 값. 예: `quiz.question`, `game.quizzes`
- 메서드: 객체가 수행하는 행동. 예: `quiz.display()`, `game.save_state()`

### 왜 두 클래스로 나눴는가

`Quiz`는 문제 하나만 책임집니다. `QuizGame`은 여러 문제와 메뉴, 점수, 파일을 책임집니다. 모든 코드를 하나의 클래스나 함수에 넣으면 수정할 때 서로 영향을 주기 쉽습니다. 책임을 나누면 코드의 위치와 이유가 분명해집니다.

### 클래스 메서드와 정적 메서드

`Quiz.from_dict()`에는 `@classmethod`가 붙어 있습니다.

```python
@classmethod
def from_dict(cls, data):
    return cls(data["question"], data["choices"], data["answer"])
```

`cls`는 `Quiz` 클래스 자신입니다. 저장된 딕셔너리를 바탕으로 새 객체를 만드는 또 하나의 생성 방법입니다.

`show_menu()`와 `read_number()`에는 `@staticmethod`가 붙어 있습니다. 이 메서드들은 객체의 속성인 `self`를 사용하지 않지만, 게임과 관련된 기능이라 `QuizGame` 안에 묶어 두었습니다.

---

## 8. 모듈과 `import`

Python 파일 하나를 모듈이라고 생각할 수 있습니다. 다른 파일에 있는 클래스를 쓰려면 가져와야 합니다.

```python
from quiz_game import QuizGame
```

위 문장은 `quiz_game.py`에서 `QuizGame`이라는 이름을 가져옵니다. 파일을 역할별로 나눠도 `import`를 통해 서로 연결할 수 있습니다.

### `if __name__ == "__main__"`

`main.py` 마지막에는 다음 코드가 있습니다.

```python
if __name__ == "__main__":
    main()
```

`python3 main.py`로 직접 실행했을 때만 `main()`을 호출하라는 뜻입니다. 다른 파일이 테스트를 위해 `main.py`를 가져와도 게임이 갑자기 시작되지 않습니다.

---

## 9. 입력값을 바로 믿으면 안 되는 이유

사용자는 정상적인 숫자만 입력하지 않을 수 있습니다.

- 아무것도 쓰지 않고 Enter
- 앞뒤에 공백이 있는 `  3  `
- 숫자가 아닌 `abc`
- 메뉴 범위를 벗어난 `9`

이 프로젝트는 다음 순서로 검사합니다.

```text
input()으로 문자열 받기
    ↓
strip()으로 앞뒤 공백 제거
    ↓
빈 문자열인지 확인
    ↓
int()로 숫자 변환 시도
    ↓
최솟값과 최댓값 범위 확인
    ↓
올바르면 반환, 아니면 다시 입력
```

`strip()`은 문자열 앞뒤의 공백과 줄바꿈을 없앱니다.

```python
"  3  ".strip()  # "3"
```

문제나 선택지도 `read_text()`로 받아 빈 값이 저장되지 않게 합니다.

---

## 10. 파일 입출력

### 파일 열기

```python
with self.state_path.open("r", encoding="utf-8") as state_file:
    data = json.load(state_file)
```

- `"r"`: 읽기 모드
- `"w"`: 쓰기 모드
- `encoding="utf-8"`: 한글을 올바르게 처리할 문자 인코딩
- `with`: 블록이 끝나면 파일을 자동으로 닫아 줌

`with`를 사용하지 않으면 직접 `close()`를 호출해야 합니다. 닫는 것을 잊으면 파일 자원이 계속 열려 있거나 저장이 완전히 반영되지 않는 문제가 생길 수 있습니다.

### 프로젝트 루트 경로 구하기

```python
project_root = Path(__file__).resolve().parent
self.state_path = project_root / "state.json"
```

- `__file__`: 현재 Python 파일의 경로
- `resolve()`: 절대 경로로 정리
- `parent`: 파일이 들어 있는 폴더
- `/ "state.json"`: 폴더와 파일 이름 연결

터미널이 어느 폴더에서 프로그램을 실행했는지와 관계없이 코드 파일이 있는 프로젝트 루트의 `state.json`을 찾게 됩니다.

---

## 11. JSON과 객체 변환

JSON은 서로 다른 프로그램에서도 읽기 쉬운 텍스트 데이터 형식입니다.

Python 객체는 그대로 JSON에 저장할 수 없습니다. 따라서 `Quiz` 객체를 딕셔너리로 바꿉니다.

```python
def to_dict(self):
    return {
        "question": self.question,
        "choices": self.choices,
        "answer": self.answer,
    }
```

저장할 때는 모든 퀴즈를 변환합니다.

```python
"quizzes": [quiz.to_dict() for quiz in self.quizzes]
```

이 한 줄은 리스트 컴프리헨션입니다. 일반 반복문으로 쓰면 다음과 같은 뜻입니다.

```python
quiz_data = []
for quiz in self.quizzes:
    quiz_data.append(quiz.to_dict())
```

파일에서 읽은 딕셔너리는 다시 객체로 바꿉니다.

```python
loaded_quizzes = [Quiz.from_dict(item) for item in quiz_items]
```

이 과정을 **직렬화와 역직렬화**라고 부르기도 합니다.

### `json.dump()`의 옵션

```python
json.dump(data, state_file, ensure_ascii=False, indent=4)
```

- `ensure_ascii=False`: 한글을 `\uXXXX` 형태가 아닌 읽을 수 있는 글자로 저장
- `indent=4`: 들여쓰기 네 칸을 사용해 파일을 보기 좋게 정리

---

## 12. 데이터 영속성

프로그램 안의 변수는 프로그램이 끝나면 사라집니다. 파일이나 데이터베이스에 기록하면 다음 실행에서도 다시 읽을 수 있습니다. 이것을 **데이터 영속성**이라고 합니다.

이 프로젝트에서 저장되는 값은 다음 두 가지입니다.

1. 기본 퀴즈와 사용자가 추가한 퀴즈
2. 지금까지의 최고 점수

새 퀴즈를 추가한 직후와 새 최고 점수가 나온 직후 `save_state()`를 호출합니다. 종료할 때도 한 번 더 저장합니다. 따라서 프로그램을 재실행하면 `load_state()`가 이전 상태를 복구합니다.

---

## 13. `try/except` 예외 처리

예외는 프로그램 실행 중 생기는 오류 상황입니다. 모든 예외를 무조건 숨기기보다, 예상할 수 있고 회복 가능한 상황을 골라 처리해야 합니다.

### 숫자로 바꿀 수 없는 입력

```python
try:
    number = int(raw_value)
except ValueError:
    print("숫자를 입력하세요.")
```

### 저장 파일 관련 예외

이 프로젝트가 처리하는 주요 예외는 다음과 같습니다.

| 예외 | 발생 예시 | 처리 방법 |
|---|---|---|
| `FileNotFoundError` | 첫 실행이라 `state.json`이 없음 | 기본 문제로 새 파일 생성 |
| `json.JSONDecodeError` | JSON 괄호나 쉼표가 깨짐 | 안내 후 기본 데이터로 복구 |
| `KeyError` | `quizzes` 필드가 없음 | 잘못된 데이터로 판단해 복구 |
| `TypeError`, `ValueError` | 선택지나 점수 자료형·범위가 잘못됨 | 잘못된 데이터로 판단해 복구 |
| `OSError` | 권한이나 디스크 문제로 읽기·쓰기 실패 | 오류 안내, 가능한 상태 유지 |
| `KeyboardInterrupt` | 사용자가 `Ctrl+C` 입력 | 현재 상태 저장 후 종료 |
| `EOFError` | 입력 스트림이 닫힘 | 현재 상태 저장 후 종료 |

`except Exception:`처럼 모든 오류를 한꺼번에 잡으면 개발자가 고쳐야 하는 버그까지 숨길 수 있습니다. 현재 코드가 예상하는 오류 종류를 구체적으로 적은 이유입니다.

---

## 14. 점수 계산 이해하기

```python
score = round(correct_count / total * 100)
```

5문제 중 4문제를 맞혔다면 다음 순서로 계산합니다.

```text
4 / 5 = 0.8
0.8 × 100 = 80
round(80) = 80
```

최고 점수가 없거나 새 점수가 더 높으면 기록을 바꿉니다.

```python
if self.best_score is None or score > self.best_score["score"]:
```

`or`는 둘 중 하나만 참이어도 전체 조건을 참으로 만듭니다. Python은 왼쪽 조건이 참이면 오른쪽을 검사하지 않습니다. 첫 게임에서는 `self.best_score`가 `None`이지만 오른쪽의 딕셔너리 접근을 하지 않으므로 오류가 나지 않습니다. 이것을 단축 평가라고 합니다.

---

## 15. 코드 파일별로 읽는 방법

### `main.py`

가장 먼저 읽을 파일입니다. `QuizGame` 객체를 하나 만들고 `run()`을 실행합니다. 프로그램의 시작점만 담당해서 매우 짧습니다.

### `quiz.py`

다음 순서로 읽습니다.

1. `__init__()`에서 어떤 값을 검사하고 저장하는지 확인
2. `display()`에서 선택지를 어떻게 반복 출력하는지 확인
3. `is_correct()`의 반환값 확인
4. `to_dict()`와 `from_dict()`가 서로 반대 작업인지 확인

### `quiz_data.py`

`create_default_quizzes()`가 `Quiz` 객체 다섯 개가 든 리스트를 반환합니다. `state.json`이 없거나 손상됐을 때 이 함수가 사용됩니다.

### `quiz_game.py`

파일이 길기 때문에 기능별로 나눠 읽습니다.

1. `__init__()`, `load_state()`, `save_state()`: 상태 준비
2. `show_menu()`, `read_number()`, `read_text()`: 화면과 입력
3. `play_quizzes()`: 게임 진행과 점수
4. `add_quiz()`, `list_quizzes()`, `show_best_score()`: 메뉴별 기능
5. `run()`: 위 기능을 하나의 반복 흐름으로 연결

---

## 16. 자동 테스트

테스트는 사람이 매번 모든 메뉴를 눌러 보지 않아도 중요한 동작이 계속 맞는지 확인하는 코드입니다. 외부 라이브러리 없이 Python 표준 라이브러리 `unittest`를 사용했습니다.

```bash
python3 -m unittest discover -s tests -v
```

현재 테스트가 확인하는 내용은 다음과 같습니다.

- 정답과 오답 판정
- `Quiz` 객체와 딕셔너리 사이의 변환
- 선택지가 4개가 아닐 때 거부
- 정답 번호가 범위를 벗어날 때 거부
- 저장 파일이 없을 때 기본 퀴즈 생성
- JSON 파일이 손상됐을 때 복구
- 종료 후 재실행해도 최고 점수 유지
- 빈 값, 문자, 범위 밖 숫자 뒤에 정상 숫자를 넣었을 때 재입력 처리
- 모든 문제를 맞혔을 때 최고 점수 100점 저장

테스트에서는 `tempfile.TemporaryDirectory()`로 임시 폴더를 만듭니다. 실제 `state.json`을 바꾸지 않으면서 파일 저장을 확인하기 위해서입니다.

---

## 17. Git이 필요한 이유

Git은 파일의 변경 이력을 기록하는 도구입니다. 저장 버튼이 현재 파일 하나를 보존한다면, Git 커밋은 프로젝트 전체의 의미 있는 시점을 이름과 함께 남깁니다.

Git을 사용하면 다음이 가능합니다.

- 언제 어떤 기능을 바꿨는지 확인
- 잘못 바꾼 내용을 이전 상태와 비교
- 새 기능을 별도 브랜치에서 안전하게 작업
- 여러 사람이 각자 작업한 뒤 병합
- GitHub에 올려 다른 컴퓨터에서도 내려받기

### 필수 명령어 7종

#### `git init`

현재 폴더를 새 Git 저장소로 만듭니다.

```bash
git init
```

한 저장소에서 처음 한 번만 하면 됩니다.

#### `git add`

다음 커밋에 포함할 변경을 준비 영역에 올립니다.

```bash
git add quiz.py
git add main.py quiz_game.py
```

#### `git commit`

준비한 변경을 하나의 이력으로 기록합니다.

```bash
git commit -m "퀴즈 객체의 기본 구조 작성"
```

커밋 메시지는 `수정`, `작업`처럼 모호하게 쓰기보다 무엇이 달라졌는지 드러나게 씁니다.

#### `git push`

로컬 커밋을 GitHub 원격 저장소로 보냅니다.

```bash
git push -u origin 현재-브랜치-이름
```

`-u`를 처음 한 번 지정하면 다음부터는 `git push`만 입력해도 연결된 브랜치로 올라갑니다.

#### `git pull`

GitHub의 새 커밋을 현재 로컬 브랜치로 가져와 반영합니다.

```bash
git pull
```

#### `git checkout`

브랜치를 이동하거나 새 브랜치를 만들어 이동합니다.

```bash
git checkout -b 기능/퀴즈-풀기
git checkout main
```

첫 명령의 `-b`는 새 브랜치를 만든다는 뜻입니다.

#### `git clone`

원격 저장소 전체를 새 로컬 폴더로 복제합니다.

```bash
git clone https://github.com/djfksjd/codyssey-1-2.git
```

`pull`은 이미 내려받은 저장소를 최신화하고, `clone`은 저장소가 없는 곳에 처음 복제한다는 차이가 있습니다.

---

## 18. 브랜치, 병합, PR

### 브랜치

브랜치는 기존 코드에서 갈라져 나온 독립 작업선입니다. 새 기능이 완성되기 전까지 `main`을 안정적으로 유지할 수 있습니다.

```bash
git checkout -b 기능/퀴즈-풀기
```

### 병합

브랜치의 작업을 `main`에 합치는 과정입니다.

```bash
git checkout main
git merge --no-ff 기능/퀴즈-풀기 -m "퀴즈 풀기 기능 브랜치 병합"
```

`--no-ff`를 사용하면 브랜치에서 작업하고 병합했다는 별도 병합 커밋이 남습니다. 과제에서 브랜치 생성과 병합 기록을 확인하기도 쉽습니다.

### Pull Request

PR은 GitHub에서 한 브랜치의 변경을 다른 브랜치에 합쳐 달라고 요청하는 과정입니다. 제목과 본문에 변경 이유, 주요 기능, 테스트 결과를 적고 코드를 확인한 뒤 병합합니다.

권장 흐름은 다음과 같습니다.

```text
새 브랜치 생성
→ 기능 구현
→ 테스트
→ 커밋
→ GitHub에 push
→ PR 생성
→ 변경 내용 확인
→ main에 병합
```

### 커밋과 push의 차이

- 커밋: 내 컴퓨터의 Git 저장소에 이력을 남김
- push: 그 로컬 이력을 GitHub에 전송

인터넷이 없어도 커밋은 할 수 있지만 push는 원격 연결이 필요합니다.

---

## 19. `clone`과 `pull` 실습 절차

개발을 마친 뒤 별도 폴더에서 다음처럼 실습할 수 있습니다. 같은 폴더 안에 다시 clone하지 말고 원래 프로젝트와 나란한 별도 폴더를 사용합니다.

```bash
cd ..
git clone https://github.com/djfksjd/codyssey-1-2.git codyssey-1-2-clone
cd codyssey-1-2-clone
```

복제된 저장소의 README에 한 줄을 추가한 뒤 커밋하고 push합니다.

```bash
git add README.md
git commit -m "복제 저장소 실행 확인 내용 추가"
git push
```

그다음 원래 폴더로 돌아와 가져옵니다.

```bash
cd ../codyssey-1-2
git pull
```

확인은 다음 명령으로 할 수 있습니다.

```bash
git log --oneline --graph --all
git status
```

주의할 점은 두 폴더에서 같은 줄을 서로 다르게 수정하면 충돌이 생길 수 있다는 것입니다. 실습 중에는 원래 폴더의 작업을 모두 커밋한 뒤 진행하는 것이 안전합니다.

---

## 20. 자주 생기는 문제와 해결 방법

### `python3: command not found`

Python이 설치되지 않았거나 명령 이름이 다른 경우입니다. Windows에서는 `python --version`과 `python main.py`를 시도합니다.

### `ModuleNotFoundError`

프로젝트 파일 일부가 없거나 다른 폴더에서 잘못 실행했는지 확인합니다. `main.py`, `quiz.py`, `quiz_data.py`, `quiz_game.py`가 같은 프로젝트 루트에 있어야 합니다.

### 한글이 깨짐

터미널이 UTF-8을 지원하는지 확인합니다. `state.json`을 다른 편집기로 저장했다면 UTF-8 인코딩인지 확인합니다.

### 저장 파일을 직접 고친 뒤 복구 메시지가 나옴

JSON은 큰따옴표, 쉼표, 중괄호와 대괄호 위치가 정확해야 합니다. 문법이나 필드 형태가 잘못되면 프로그램은 기본 퀴즈로 복구합니다.

### `git push`가 거절됨

원격 저장소에 로컬에 없는 커밋이 있을 수 있습니다. 작업 파일을 먼저 커밋하고 `git pull`로 변경을 가져온 뒤 충돌 여부를 확인합니다. 인증이나 저장소 권한 문제라면 GitHub 로그인 상태도 확인합니다.

### Git 변경 상태 확인

```bash
git status
git diff
git log --oneline --graph --decorate --all
```

문제가 생기면 바로 명령을 여러 개 실행하기보다 위 세 명령으로 현재 상태부터 확인합니다.

---

## 21. 발표나 질문 대비용 핵심 답변

문장을 그대로 외우기보다 코드에서 해당 부분을 찾아 자기 말로 설명해 보는 것이 좋습니다.

### 변수는 무엇이고 왜 쓰나요?

값을 저장하고 다시 사용하기 위해 붙인 이름입니다. 이 프로젝트에서는 `correct_count`처럼 값의 뜻을 이름에 담아서 계산 과정을 이해하기 쉽게 만들었습니다.

### 리스트와 딕셔너리의 차이는 무엇인가요?

리스트는 순서가 있는 여러 값을 번호로 찾고, 딕셔너리는 키와 값을 짝지어 이름으로 찾습니다. 선택지와 퀴즈 목록은 리스트, 최고 점수의 세부 값은 딕셔너리로 저장했습니다.

### `for`와 `while`은 언제 사용했나요?

저장된 퀴즈나 선택지처럼 반복 대상과 횟수가 분명할 때 `for`를 사용했습니다. 사용자가 올바른 값을 넣거나 종료를 고를 때까지 반복해야 하는 입력과 메뉴에는 `while`을 사용했습니다.

### 클래스는 왜 사용했나요?

관련 데이터와 행동을 역할별로 묶기 위해 사용했습니다. `Quiz`는 문제 하나, `QuizGame`은 전체 게임을 책임지게 해서 코드를 찾고 고치기 쉽게 만들었습니다.

### `self`는 무엇인가요?

현재 메서드를 실행하는 객체 자신입니다. `self.answer`는 모든 퀴즈가 공유하는 값이 아니라 현재 퀴즈 객체가 가진 정답을 뜻합니다.

### JSON을 사용한 이유는 무엇인가요?

사람이 직접 읽을 수 있고 Python의 리스트와 딕셔너리를 쉽게 저장하고 불러올 수 있기 때문입니다. 프로그램이 종료돼도 퀴즈와 점수가 남게 했습니다.

### 파일이 깨지면 어떻게 되나요?

JSON 읽기와 데이터 변환을 `try/except`로 감쌌습니다. 파일이 없거나 문법과 값의 형태가 잘못되면 안내하고 기본 퀴즈 다섯 개로 복구합니다.

### `clone`과 `pull`의 차이는 무엇인가요?

`clone`은 원격 저장소가 로컬에 없을 때 전체를 처음 복제합니다. `pull`은 이미 복제된 로컬 저장소에 원격의 최신 변경을 가져옵니다.

### 커밋을 여러 개로 나눈 이유는 무엇인가요?

기능별 변화와 작업 의도를 기록하기 위해서입니다. 문제가 생겼을 때 어느 기능부터 달라졌는지 찾기 쉽고, 코드 검토도 작은 단위로 할 수 있습니다.

---

## 22. 스스로 확인하는 체크리스트

코드를 보지 않고 아래 항목에 답하거나 직접 보여 줄 수 있으면 과제의 핵심을 이해한 것입니다.

- [ ] `main.py`에서 프로그램이 시작되는 과정을 설명할 수 있다.
- [ ] `int`, `str`, `bool`, `list`, `dict`의 예를 코드에서 찾을 수 있다.
- [ ] 메뉴에서 `if/elif/else`가 필요한 이유를 설명할 수 있다.
- [ ] `for`와 `while`을 서로 바꾸면 왜 어색한지 설명할 수 있다.
- [ ] 매개변수와 반환값이 있는 메서드를 하나 골라 설명할 수 있다.
- [ ] 클래스, 객체, `__init__`, `self`, 속성, 메서드의 차이를 설명할 수 있다.
- [ ] `Quiz`와 `QuizGame`의 책임이 어떻게 다른지 설명할 수 있다.
- [ ] `state.json`의 각 필드를 설명할 수 있다.
- [ ] `to_dict()`와 `from_dict()`가 필요한 이유를 설명할 수 있다.
- [ ] 파일이 없거나 깨졌을 때 어떤 예외 처리가 실행되는지 설명할 수 있다.
- [ ] `Ctrl+C`로 입력을 중단해도 안전하게 끝나는 위치를 찾을 수 있다.
- [ ] Git 필수 명령어 7종의 역할을 각각 말할 수 있다.
- [ ] 브랜치를 만든 뒤 커밋하고 병합하는 과정을 설명할 수 있다.
- [ ] `clone`과 `pull`을 직접 실행하고 차이를 설명할 수 있다.
- [ ] 자동 테스트를 실행하고 결과가 의미하는 바를 설명할 수 있다.

마지막으로 가장 좋은 복습 방법은 작은 부분을 가리고 다시 작성해 보는 것입니다. 먼저 `Quiz.is_correct()`, 다음에는 `read_number()`, 마지막에는 `main.py`부터 메뉴 실행까지 순서대로 직접 만들어 보면 문법이 실제 프로그램 안에서 어떻게 이어지는지 확실히 이해할 수 있습니다.
