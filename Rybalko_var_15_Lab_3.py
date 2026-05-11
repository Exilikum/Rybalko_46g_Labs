def recursive_power(base, exp):
    # Рівень 1: Рекурсивне піднесення до степеня
    if exp == 0:
        return 1
    elif exp > 0:
        return base * recursive_power(base, exp - 1)
    else:
        return 1 / recursive_power(base, -exp)

def char_frequency(s):
    # Рівень 2: Підрахунок частоти символів тільки через індекси та length
    freq = {}
    for i in range(len(s)):
        char = s[i]
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1
    return freq

def multiply_matrices(A, B):
    # Рівень 3: Множення двох матриць n * n
    n = len(A)
    # Створюємо порожню матрицю розміром n * n, заповнену нулями
    C = [[0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]
    return C

def main():
    print("=== Рівень 1, Завдання 5 ===")
    try:
        b = float(input("Введіть число (основу): "))
        e = int(input("Введіть цілий степінь: "))
        print(f"Результат: {recursive_power(b, e)}")
    except ValueError:
        print("Помилка вводу: потрібні числа.")

    print("\n=== Рівень 2, Завдання 5 ===")
    text = input("Введіть рядок для підрахунку символів: ")
    freq_dict = char_frequency(text)
    print("Частота символів:")
    for k, v in freq_dict.items():
        print(f"'{k}': {v}")

    print("\n=== Рівень 3, Завдання 5 ===")
    try:
        n = int(input("Введіть розмірність матриць n (наприклад, 2 для матриці 2x2): "))
        print("--- Введення матриці A ---")
        A = []
        for i in range(n):
            row = [float(x) for x in input(f"Введіть рядок {i+1} через пробіл: ").split()]
            A.append(row)
        
        print("--- Введення матриці B ---")
        B = []
        for i in range(n):
            row = [float(x) for x in input(f"Введіть рядок {i+1} через пробіл: ").split()]
            B.append(row)
            
        C = multiply_matrices(A, B)
        print("--- Результат множення (Матриця C) ---")
        for row in C:
            print(row)
    except Exception:
        print("Помилка: неправильно введені розмірності або дані матриці.")

if __name__ == "__main__":
    main()