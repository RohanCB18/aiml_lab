board = [[' ']*3 for _ in range(3)]

def print_board():
  for row in board:
    print(' '.join(row))

def is_winner(player):

  for row in board:
    if all(cell == player for cell in row):
      return True

  for col in zip(*board):
    if all(cell == player for cell in col):
      return True

  if all(board[i][i] == player for i in range(3)):
    return True

  if all(board[i][2-i] == player for i in range(3)):
    return True

  return False




def is_draw():
  if all(cell != ' ' for row in board for cell in row):
    return True
  else:
   return False



def dfs(player):

  if is_winner('X'):
    return 1

  if is_winner('O'):
    return -1

  if is_draw():
    return 0

  if player == 'X':
    best_score = -float('inf')
  else:
    best_score = float('inf')

  for i in range(3):
    for j in range(3):
      if board[i][j] == ' ':
        board[i][j] = player
        next_player = 'O' if player == 'X' else 'X'
        score = dfs(next_player)
        board[i][j] = ' '
        if player == 'X':
          best_score = max(best_score,score)
        else:
          best_score = min(best_score,score)

  return best_score


def play():
  player = 'X'
  while True:
    print_board()

    if is_winner('X') or is_winner('O') or is_draw():
      print("game over")

      if is_winner('X'):
        print("X won the game")

      elif is_winner('Y'):
        print("Y won the game")

      else:
        print("Game is draw")

      break


    if player == 'X':
        best_move = None
        best_score = -float('inf')

        for i in range(3):
          for j in range(3):
            if board[i][j] == ' ':
              board[i][j] = 'X'
              score = dfs('O')
              board[i][j] = ' '

              if score > best_score:
                best_score = score
                best_move = (i,j)


        if best_move:
          board[best_move[0]][best_move[1]] = 'X'

    else:
      try:
        r = int(input("enter row (0..2)"))
        c = int(input("enter col (0..2)"))

        if board[r][c] == ' ':
          board[r][c] = 'O'
        else:
          print("taken!")

      except Exception as e:
        print("error",e)

    player = '0' if player == 'X' else 'X'


play()
