import random

class Board:
    def __init__(self, is_computer=False):
        self.size = 10
        self.grid = [['.' for _ in range(self.size)] for _ in range(self.size)]
        self.ships = []
        self.is_computer = is_computer
        self.shots = set()
        self.ship_cells = set()
        self.hit_cells = set()

    def is_valid_placement(self, r, c, length, orientation):
        # Перевірка виходу за межі поля
        if orientation == 'H' and c + length > self.size: return False
        if orientation == 'V' and r + length > self.size: return False

        # Перевірка на сусідні кораблі (мінімум 1 клітинка по всім напрямкам)
        for i in range(length):
            cur_r = r + (i if orientation == 'V' else 0)
            cur_c = c + (i if orientation == 'H' else 0)
            
            for dr in [-1, 0, 1]:
                for dc in [-1, 0, 1]:
                    nr, nc = cur_r + dr, cur_c + dc
                    if 0 <= nr < self.size and 0 <= nc < self.size:
                        if (nr, nc) in self.ship_cells:
                            return False
        return True

    def place_ship(self, length):
        while True:
            r = random.randint(0, self.size - 1)
            c = random.randint(0, self.size - 1)
            orientation = random.choice(['H', 'V'])
            
            if self.is_valid_placement(r, c, length, orientation):
                for i in range(length):
                    cur_r = r + (i if orientation == 'V' else 0)
                    cur_c = c + (i if orientation == 'H' else 0)
                    self.ship_cells.add((cur_r, cur_c))
                    self.grid[cur_r][cur_c] = '■'
                break

    def setup_board(self):
        # Завдання: 1 корабель на 4 клітинки, 2 на 2 клітинки, 2 на 1 клітинку
        ship_sizes = [4, 2, 2, 1, 1]
        for size in ship_sizes:
            self.place_ship(size)

    def receive_shot(self, r, c):
        self.shots.add((r, c))
        if (r, c) in self.ship_cells:
            self.hit_cells.add((r, c))
            self.grid[r][c] = 'X' # Влучання
            return True
        else:
            self.grid[r][c] = 'O' # Промах
            return False

    def all_sunk(self):
        return len(self.hit_cells) == len(self.ship_cells)

    def print_board(self, hidden=False):
        print("   0 1 2 3 4 5 6 7 8 9")
        for r in range(self.size):
            row_str = f"{r}  "
            for c in range(self.size):
                cell = self.grid[r][c]
                # Приховуємо кораблі комп'ютера
                if hidden and cell == '■':
                    row_str += '. '
                else:
                    row_str += f"{cell} "
            print(row_str)

class BattleshipGame:
    def __init__(self):
        self.player_board = Board(is_computer=False)
        self.computer_board = Board(is_computer=True)
        self.player_board.setup_board()
        self.computer_board.setup_board()

    def play(self):
        print("=== ГРА: МОРСЬКИЙ БІЙ ===")
        print("Ваша ціль: знищити всі кораблі комп'ютера.")
        print("Позначення: '.' - пусто, '■' - ваш корабель, 'O' - промах, 'X' - влучання\n")
        
        while True:
            print("\n--- ВАШЕ ПОЛЕ ---")
            self.player_board.print_board(hidden=False)
            print("\n--- ВОРОЖЕ ПОЛЕ ---")
            self.computer_board.print_board(hidden=True)
            
            # Хід гравця
            try:
                coords = input("\nВаш хід (введіть рядок і стовпець від 0 до 9 через пробіл, наприклад '3 4'): ")
                r, c = map(int, coords.split())
                if not (0 <= r < 10 and 0 <= c < 10):
                    print("Помилка: Координати за межами поля!")
                    continue
                if (r, c) in self.computer_board.shots:
                    print("Ви вже стріляли в цю клітинку! Спробуйте іншу.")
                    continue
                
                hit = self.computer_board.receive_shot(r, c)
                if hit:
                    print(f">>> ВИ ВЛУЧИЛИ У ВОРОЖИЙ КОРАБЕЛЬ по координатам {r} {c}!")
                else:
                    print(f">>> ПРОМАХ по координатам {r} {c}.")
                    
                if self.computer_board.all_sunk():
                    print("\n" + "="*40)
                    print("ВІТАЄМО! ВИ ПЕРЕМОГЛИ! Всі ворожі кораблі знищено!")
                    self.computer_board.print_board(hidden=False)
                    break
                    
            except ValueError:
                print("Помилка вводу. Будь ласка, введіть два числа через пробіл.")
                continue
            
            # Хід комп'ютера
            while True:
                comp_r = random.randint(0, 9)
                comp_c = random.randint(0, 9)
                if (comp_r, comp_c) not in self.player_board.shots:
                    print(f"\nКомп'ютер стріляє по координатам {comp_r} {comp_c}...")
                    comp_hit = self.player_board.receive_shot(comp_r, comp_c)
                    if comp_hit:
                        print(">>> КОМП'ЮТЕР ВЛУЧИВ У ВАШ КОРАБЕЛЬ!")
                    else:
                        print(">>> Комп'ютер промахнувся.")
                    break
            
            if self.player_board.all_sunk():
                print("\n" + "="*40)
                print("НА ЖАЛЬ, КОМП'ЮТЕР ПЕРЕМІГ! Всі ваші кораблі знищено!")
                self.player_board.print_board(hidden=False)
                break

if __name__ == '__main__':
    game = BattleshipGame()
    game.play() 