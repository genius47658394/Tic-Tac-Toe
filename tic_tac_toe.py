def check_win_horizontal(grid: list[list[str]]):
    for line in grid:
        if line[0] != '.' and line[0] == line[1] == line[2]:
            return True
    return False


def check_win_diagonal(grid: list[list[str]]):
    if grid[0][0] != '.' and grid[0][0] == grid[1][1] == grid[2][2]:
        return True
    
    if grid[0][2] != '.' and grid[0][2] == grid[1][1] == grid[2][0]:
        return True
    
    return False


def check_win_vertical(grid: list[list[str]]):
    for col in range(3):
        if grid[0][col] != '.' and grid[0][col] == grid[1][col] == grid[2][col]:
            return True
    return False


def check_win(grid: list[list[str]]):
    return (check_win_diagonal(grid) or 
            check_win_horizontal(grid) or 
            check_win_vertical(grid))


def is_valid_move(grid, y, x):
    return 0 <= y < 3 and 0 <= x < 3 and grid[y][x] == '.'


def print_grid(grid):
    print("\n  0 1 2")
    for i, row in enumerate(grid):
        print(f"{i} {' '.join(row)}")
    print()


def main():
    grid = [['.', '.', '.'], 
            ['.', '.', '.'], 
            ['.', '.', '.']]
    
    is_circle = True
    moves_count = 0
    
    print("Добро пожаловать в Крестики-Нолики!")
    print("Ходите: строка (0-2) столбец (0-2)")
    
    while moves_count < 9:
        current_player = "Нолики (o)" if is_circle else "Крестики (x)"
        print(f"\nХод: {current_player}")
        print_grid(grid)
        
        try:
            y = int(input("Введите строку (0-2): "))
            x = int(input("Введите столбец (0-2): "))
        except ValueError:
            print("Ошибка! Введите числа от 0 до 2.")
            continue
            
        if not is_valid_move(grid, y, x):
            print("Неверный ход! Клетка занята или вне диапазона.")
            continue
            
        symbol = 'o' if is_circle else 'x'
        grid[y][x] = symbol
        moves_count += 1
        
        if check_win(grid):
            print_grid(grid)
            winner = "Нолики (o)" if is_circle else "Крестики (x)"
            print(f"🎉 Победили {winner}!")
            return
            
        is_circle = not is_circle
    
    print_grid(grid)
    print("🤝 Ничья!")

if __name__ == '__main__':
    main()