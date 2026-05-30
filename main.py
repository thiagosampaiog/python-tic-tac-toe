import random

def display_board(board):
    print('+-------+-------+-------+')
    print('|       |       |       |')
    print(f'|   {board[0][0]}   |   {board[0][1]}   |   {board[0][2]}   |')
    print('|       |       |       |')
    print('+-------+-------+-------+')
    print('|       |       |       |')
    print(f'|   {board[1][0]}   |   {board[1][1]}   |   {board[1][2]}   |')
    print('|       |       |       |')
    print('+-------+-------+-------+')
    print('|       |       |       |')   
    print(f'|   {board[2][0]}   |   {board[2][1]}   |   {board[2][2]}   |')
    print('|       |       |       |')
    print('+-------+-------+-------+')


def enter_move(board):
    try:
        move = int(input('Enter your move: '))
        
        if not 1 <= move <= 9:
            print('movimento inválido, escolha de 1-9')
            return
        
        row = (move - 1) // 3
        col = (move - 1) % 3
        
        if board[row][col] in ['X', 'O']:
            print('Posição Ja está preenchida')
            return enter_move(board)
        
        board[row][col] = "O"
        
        return board
    except: 
        print('Movimento inválido')
        return enter_move(board)

def make_list_of_free_fields(board):
    free = []
    for i in range(3):
      for j in range(3):
        if(board[i][j] not in ['X','O']):
            free.append((i, j))
    return free

def victory_for(board, sign):
    
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] == sign:
            return True

    for row in range(3):
        if board[row][0] == board[row][1] == board[row][2] == sign:
            return True
    
    if board[0][0] == board[1][1] == board[2][2] == sign:
        return True
        
    if board[0][2] == board[1][1] == board[2][0] == sign:
        return True
    
    return False
    

def draw_move(board):
    free = make_list_of_free_fields(board)
    row_col = random.choice(free)
    board[row_col[0]][row_col[1]] = 'X'
    return board

def game(board):
    board[1][1] = 'X'
    while True:
        
        display_board(board)

        enter_move(board)
        
        if victory_for(board, "O"):
            display_board(board)
            print("Você Venceu!")
            break

        if not make_list_of_free_fields(board):
            display_board(board)
            print("Empate!")
            break
        
        draw_move(board)

        if victory_for(board, "X"):
            display_board(board)
            print("Computador ganhou!")
            break

        if not make_list_of_free_fields(board):
            display_board(board)
            print("Empate!")
            break
    
game([[3 * j + i + 1 for i in range(3)] for j in range(3)])
        
        