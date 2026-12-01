import random
SYSTEMS = [
    ("двоичную (2)", bin),
    ("восьмеричную (8)", oct),
    ("шестнадцатеричную (16)", hex)]
def main():
    score = 0
    total = 0

    print("=== Тренажёр ЕГЭ по информатике: Системы счисления ===")
    print("Переводите числа из десятичной системы. Для выхода введите: стоп\n")

    while True:
        number = random.randint(10, 255)
        name, func = random.choice(SYSTEMS)
        
        correct = func(number)[2:].upper()

        answer = input(f"Переведите число {number} в {name}: ").strip().upper()
        
        if answer == "СТОП":
            break

        total += 1
        if answer == correct:
            print("✔ Верно!\n")
            score += 1
        else:
            print(f"✘ Неверно. Правильный ответ: {correct}\n")
print(f"\nТренировка окончена! Правильных ответов: {score} из {total}.")

