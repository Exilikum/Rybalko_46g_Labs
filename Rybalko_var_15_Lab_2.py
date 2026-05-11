import random
from collections import Counter

def main():
    print("=== Рівень 1, Завдання 5 ===")
    # Генеруємо масив з 20 випадкових цілих чисел (наприклад, від 1 до 100)
    array_20 = [random.randint(1, 100) for _ in range(20)]
    print(f"Згенерований масив:\n{array_20}")
    
    # Знаходимо кратні 11 та сортуємо за спаданням
    multiples_of_11 = sorted([x for x in array_20 if x % 11 == 0], reverse=True)
    if multiples_of_11:
        print(f"Числа кратні 11 у порядку спадання:\n{multiples_of_11}")
    else:
        print("В масиві немає чисел кратних 11.")

    print("\n=== Рівень 2, Завдання 5 ===")
    try:
        raw_input = input("Введіть цілі числа через пробіл (наприклад: 1 2 3 4 5 6): ")
        flat_list = [int(x) for x in raw_input.split()]
        
        m = int(input("Введіть кількість рядків матриці (m): "))
        n = int(input("Введіть кількість стовпців матриці (n): "))
        
        # Перевірка коректності розмірності
        if len(flat_list) != m * n:
            print(f"Помилка: кількість введених чисел ({len(flat_list)}) не відповідає розмірності {m}x{n} ({m*n}).")
        else:
            # Формуємо двовимірний список [m][n]
            matrix = [flat_list[i * n:(i + 1) * n] for i in range(m)]
            
            print("\nПочаткова матриця:")
            for row in matrix:
                print(row)
                
            # Відображення відносно горизонтальної осі (реверс рядків)
            reflected_matrix = matrix[::-1]
            print("\nМатриця, відображена відносно горизонтальної осі:")
            for row in reflected_matrix:
                print(row)
    except ValueError:
        print("Помилка: потрібно вводити лише цілі числа.")

    print("\n=== Рівень 3, Завдання 5 ===")
    # Словник: ключ - номер авто, значення - [марка, прізвище]
    cars_db = {
        "AA1111AA": ["Toyota", "Іванов"],
        "BC2222BC": ["Ford", "Петренко"],
        "KA3333KA": ["Toyota", "Сидоренко"],
        "AI4444II": ["BMW", "Коваленко"],
        "CE5555CE": ["Ford", "Шевченко"]
    }
    
    search_num = input("Введіть номер автомобіля для пошуку (наприклад, AA1111AA або AI4444II): ").strip().upper()
    
    if search_num in cars_db:
        print(f"Власник автомобіля {search_num}: {cars_db[search_num][1]}")
    else:
        print("Автомобіль з таким номером не знайдено.")
        
    print("\nСтатистика унікальних марок:")
    brands = [info[0] for info in cars_db.values()]
    brand_counts = Counter(brands)
    for brand, count in brand_counts.items():
        print(f"Марка: {brand} - Кількість авто: {count}")

if __name__ == "__main__":
    main()