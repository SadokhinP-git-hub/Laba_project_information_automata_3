import timeit

class MooreMachine:
    def __init__(self):
        self.state = "q0"
    def step(self, input_event):
        #меняем состояние в зависимости от текущего состояния и события
        match (self.state, input_event):
            case ("q0", "x1"):
                self.state = "q1"
            case ("q0", "x2"):
                self.state = "q2"
            case ("q0", "x3"):
                self.state = "q3"
            case ("q0", "x4" | "x5"):
                self.state = "q0"

            case ("q1", "x4"):
                self.state = "q3"
            case ("q1", "x1" | "x2" | "x3" | "x5"):
                self.state = "q1"

            case ("q2", "x4"):
                self.state = "q3"
            case ("q2", "x1" | "x2" | "x3" | "x5"):
                self.state = "q2"

            case ("q3", "x1"):
                self.state = "q4" 
            case ("q3", "x2"):
                self.state = "q5" 
            case ("q3", "x3" | "x4"):
                self.state = "q3"
            case ("q3", "x5"):
                self.state = "q0"

            case ("q4", "x4"):
                self.state = "q3"
            case ("q4", "x1" | "x2" | "x3" | "x5"):
                self.state = "q1"

            case ("q5", "x4"):
                self.state = "q3"
            case ("q5", "x1" | "x2" | "x3" | "x5"):
                self.state = "q2"

            case _:
                raise ValueError(f"Неизвестное событие: {input_event}")
    def get_output(self):
        #выходной сигнал зависит ТОЛЬКО от текущего состояния
        match self.state:
            case "q0":
                return "y0 (ожидание)"
            case "q1":
                return "y1 (движение вверх)"
            case "q2":
                return "y2 (движение вниз)"
            case "q3":
                return "y3 (двери открыты)"
            case "q4":
                return "(y4, y1) (закрыть двери и вверх)"
            case "q5":
                return "(y4, y2) (закрыть двери и вниз)"


class MealyMachine:
    def __init__(self):
        self.state = "q0"
    def process(self, input_event):
        #меняем состояние и сразу возвращаем действие (зависит от состояния и входа)
        match (self.state, input_event):
            case ("q0", "x1"):
                self.state = "q1"
                return "y1 (движение вверх)"
            case ("q0", "x2"):
                self.state = "q2"
                return "y2 (движение вниз)"
            case ("q0", "x3"):
                self.state = "q3"
                return "y3 (открыть двери)"
            case ("q0", "x4" | "x5"):
                self.state = "q0"
                return "y0 (ожидание)"

            case ("q1", "x4"):
                self.state = "q3"
                return "y3 (открыть двери)"
            case ("q1", "x1" | "x2" | "x3" | "x5"):
                self.state = "q1"
                return "y1 (движение вверх)"

            case ("q2", "x4"):
                self.state = "q3"
                return "y3 (открыть двери)"
            case ("q2", "x1" | "x2" | "x3" | "x5"):
                self.state = "q2"
                return "y2 (движение вниз)"

            case ("q3", "x1"):
                self.state = "q1"
                return "(y4, y1) (закрыть двери и вверх)"
            case ("q3", "x2"):
                self.state = "q2"
                return "(y4, y2) (закрыть двери и вниз)"
            case ("q3", "x3" | "x4"):
                self.state = "q3"
                return "y3 (открыть двери)"
            case ("q3", "x5"):
                self.state = "q0"
                return "y4 (закрыть двери)"

            case _:
                raise ValueError(f"Неизвестное событие: {input_event}")
def markov_algorithm(word):
    for char in word:
        if char not in ("0", "1"):
            raise ValueError("Для НАМ нужно ввести двоичное число (только 0 и 1)")
    steps = 0
    while steps < 10000:
        match word:
            case s if "1" in s:
                word = word.replace("1", "0|", 1)
            case s if "|0" in s:
                word = word.replace("|0", "0||", 1)
            case s if "0" in s:
                word = word.replace("0", "", 1)
            case _:
                break
        steps += 1
    return word
#Тестики
while True:
    test_events = input("Введите события через пробел (x1..x5): ").split()
    if test_events and all(e in ("x1", "x2", "x3", "x4", "x5") for e in test_events):
        break
    print("Ошибка: введите события x1, x2, x3, x4 или x5 через пробел")

print("Проверка автомата Мили")
mealy = MealyMachine()
for event in test_events:
    action = mealy.process(event)
    print(f"Вход: {event} -> Состояние: {mealy.state} | Действие: {action}")

print("Проверка автомата Мура")
moore = MooreMachine()
for event in test_events:
    moore.step(event)
    action = moore.get_output()
    print(f"Вход: {event} -> Состояние: {moore.state} | Действие: {action}")


print("Сравнение скорости")
# На 1250 для 10000
events_10k = ["x1", "x4", "x2", "x4", "x5", "x3", "x1", "x4"] * 1250


def run_moore():
    m = MooreMachine()
    for e in events_10k:
        m.step(e)
        m.get_output()


def run_mealy():
    m = MealyMachine()
    for e in events_10k:
        m.process(e)


time_moore = timeit.timeit(run_moore, number=100)
time_mealy = timeit.timeit(run_mealy, number=100)

print(f"Время автомата Мура (100 прогонов по 10 000 событий): {time_moore:.4f} сек")
print(f"Время автомата Мили (100 прогонов по 10 000 событий): {time_mealy:.4f} сек")

print("Нормальный алгоритм Маркова")
while True:
    binary_str = input("(Для выхода напишите Esc) | Введите двоичное число: ").strip()
    if binary_str == "Esc":
        break
    if not binary_str:
        print("Ошибка: строка пустая")
        continue
    try:
        result = markov_algorithm(binary_str)
        print(f"Результат НАМ: '{result}' (палочек: {len(result)})")
    except ValueError as error:
        print("Ошибка:", error)
