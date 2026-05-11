import math
import random

def main():
    print("=== Рівень 1, Завдання 5 ===")
    # Площа повної поверхні зрізаного конуса
    # Формула: S = pi*R^2 + pi*r^2 + pi*l*(R+r), де l - твірна
    try:
        R = float(input("Введіть радіус нижньої основи R: "))
        r = float(input("Введіть радіус верхньої основи r: "))
        H = float(input("Введіть висоту H: "))
        
        if R < 0 or r < 0 or H < 0:
            print("Значення не можуть бути від'ємними.")
        else:
            l = math.sqrt(H**2 + (R - r)**2)
            s_full = math.pi * (R**2 + r**2 + l * (R + r))
            print(f"Площа повної поверхні зрізаного конуса: {s_full:.3f}")
    except ValueError:
        print("Помилка: вводити потрібно числа.")

    print("\n=== Рівень 2, Завдання 5 ===")
    # Визначення типу трикутника
    try:
        a = float(input("Введіть сторону a: "))
        b = float(input("Введіть сторону b: "))
        c = float(input("Введіть сторону c: "))
        
        if a + b > c and a + c > b and b + c > a:
            if a == b == c:
                print("1") # рівносторонній
            elif a == b or a == c or b == c:
                print("2") # рівнобедрений
            else:
                print("3") # різносторонній
        else:
            print("Трикутник з такими сторонами не існує")
    except ValueError:
        print("Помилка: вводити потрібно числа.")

    print("\n=== Рівень 3, Завдання 5 ===")
    # 10 серій з 0, 1, 2, сума яких дорівнює 12
    print("Згенеровані серії:")
    for i in range(1, 11):
        series = []
        current_sum = 0
        while current_sum < 12:
            num = random.randint(0, 2)
            if current_sum + num <= 12:
                series.append(num)
                current_sum += num
        print(f"Серія {i}: {series} (Сума: {sum(series)})")

if __name__ == "__main__":
    main()