import random

def ask_int(prompt, lo, hi):
    """Спрашивает целое число в диапазоне [lo, hi]. Повторяет, пока не получит."""
    while True:
        raw = input(prompt).strip()
        try:
            n = int(raw)
        except ValueError:
            print("Нужно целое число.")
            continue
        if not (lo <= n <= hi):
            print(f"Введите число от {lo} до {hi}.")
            continue
        return n

def play_game():
    """Одна партия: загадывает число и даёт 7 попыток. Возвращает True — выиграл, False — проиграл."""
    secret = random.randint(1, 100)
    attempts = 0
    print("\nЯ загадал число от 1 до 100. У вас 7 попыток.")

    while attempts < 7:
        attempts += 1
        guess = ask_int("Ваш вариант: ", 1, 100)
        if guess == secret:
            print(f"Угадали за {attempts} попыток!")
            return True
        if guess < secret:
            print("Загаданное число больше.")
        else:
            print("Загаданное число меньше.")
        print(f"Попыток осталось: {7 - attempts}.")

    print(f"Не вышло. Я загадал {secret}.")
    return False

def ask_restart():
    """Спрашивает: новая игра или выход. Возвращает True — играть, False — выйти."""
    while True:
        ans = input("\nСыграть ещё? (д/н): ").strip().lower()
        if ans in ("д", "да", "y", "yes"):
            return True
        if ans in ("н", "нет", "n", "no"):
            return False
        print("Ответьте 'д' (да) или 'н' (нет).")

def main():
    random.seed()
    print("Угадай число. После каждой партии можно начать заново или выйти.")
    while True:
        play_game()
        if not ask_restart():
            print("До свидания.")
            break

if __name__ == "__main__":
    main()