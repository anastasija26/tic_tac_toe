def print_board(board):
    """Отображает игровое поле 3x3"""
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def check_winner(board, player):
    """Проверяет наличие победителя"""
    # Строки и столбцы
    for i in range(3):
        if all([board[i][j] == player for j in range(3)]) or \
           all([board[j][i] == player for j in range(3)]):
            return True
    # Диагонали
    if all([board[i][i] == player for i in range(3)]) or \
       all([board[i][2-i] == player for i in range(3)]):
        return True
    return False

def is_board_full(board):
    """Проверяет заполненность поля"""
    return all(board[i][j] != " " for i in range(3) for j in range(3))

def get_move(player):
    """Получает корректный ход"""
    while True:
        try:
            row = int(input(f"Игрок {player}, строка (0-2): "))
            col = int(input(f"Игрок {player}, столбец (0-2): "))
            if 0 <= row <= 2 and 0 <= col <= 2:
                return row, col
            print("Введите числа от 0 до 2!")
        except ValueError:
            print("Введите числа!")

def tic_tac_toe():
    """Запускает игру в крестики нолики"""
    board = [[" " for _ in range(3)] for _ in range(3)]
    player = "X"
    
    while True:
        print_board(board)
        row, col = get_move(player)
        
        if board[row][col] == " ":
            board[row][col] = player
            
            if check_winner(board, player):
                print_board(board)
                print(f"Игрок {player} победил!")
                break
            if is_board_full(board):
                print_board(board)
                print("Ничья!")
                break
            player = "O" if player == "X" else "X"
        else:
            print("Клетка занята! Попробуйте снова.")

if __name__ == "__main__":
    tic_tac_toe()