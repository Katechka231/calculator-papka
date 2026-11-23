print("Простой калькулятор")
print("Доступные действия: +, -, *, /")

while True:
    action = input("Введите действие (или 'выход' для завершения): ")
    
    if action.lower() == 'выход':
        print("Калькулятор закрыт.")
        break

    if action not in ['+', '-', '*', '/']:
        print("Ошибка: неизвестное действие.")
        continue

    num1 = float(input("Введите первое число: "))
    num2 = float(input("Введите второе число: "))

    if action == '+':
        result = num1 + num2
    elif action == '-':
        result = num1 - num2
    elif action == '*':
        result = num1 * num2
    elif action == '/':
        if num2 == 0:
            print("Ошибка: на ноль делить нельзя!")
            continue
        result = num1 / num2

    print(f"Результат: {result}\n")