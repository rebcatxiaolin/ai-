# evaluation.py

def evaluate(board):
    score = 0
    for x in range(len(board)):
        for y in range(len(board[0])):
            if board[x][y] != '.':
                score += score_position(board, x, y, board[x][y])
    return score

def score_position(board, x, y, player):
    directions = [(1, 0), (0, 1), (1, 1), (1, -1)]
    score = 0
    for dx, dy in directions:
        count = 1
        for step in range(1, 5):
            nx, ny = x + step * dx, y + step * dy
            if 0 <= nx < len(board) and 0 <= ny < len(board[0]) and board[nx][ny] == player:
                count += 1
            else:
                break
        score += count * count
    return score if player == 'X' else -score
