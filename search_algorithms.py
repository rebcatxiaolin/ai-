# search_algorithms.py

from evaluation import evaluate


def minimax(board, depth, is_maximizing):
    winner = board.check_winner()
    if winner == 'X':
        return 1000 - depth
    elif winner == 'O':
        return -1000 + depth
    elif depth == 0:
        return evaluate(board.board)

    if is_maximizing:
        max_eval = -float('inf')
        for x in range(board.size):
            for y in range(board.size):
                if board.board[x][y] == '.':
                    board.make_move(x, y)
                    eval = minimax(board, depth - 1, False)
                    board.board[x][y] = '.'
                    max_eval = max(max_eval, eval)
        return max_eval
    else:
        min_eval = float('inf')
        for x in range(board.size):
            for y in range(board.size):
                if board.board[x][y] == '.':
                    board.make_move(x, y)
                    eval = minimax(board, depth - 1, True)
                    board.board[x][y] = '.'
                    min_eval = min(min_eval, eval)
        return min_eval


def alpha_beta(board, depth, alpha, beta, is_maximizing):
    winner = board.check_winner()
    if winner == 'X':
        return 1000 - depth
    elif winner == 'O':
        return -1000 + depth
    elif depth == 0:
        return evaluate(board.board)

    if is_maximizing:
        max_eval = -float('inf')
        for x in range(board.size):
            for y in range(board.size):
                if board.board[x][y] == '.':
                    board.make_move(x, y)
                    eval = alpha_beta(board, depth - 1, alpha, beta, False)
                    board.board[x][y] = '.'
                    max_eval = max(max_eval, eval)
                    alpha = max(alpha, eval)
                    if beta <= alpha:
                        break
        return max_eval
    else:
        min_eval = float('inf')
        for x in range(board.size):
            for y in range(board.size):
                if board.board[x][y] == '.':
                    board.make_move(x, y)
                    eval = alpha_beta(board, depth - 1, alpha, beta, True)
                    board.board[x][y] = '.'
                    min_eval = min(min_eval, eval)
                    beta = min(beta, eval)
                    if beta <= alpha:
                        break
        return min_eval


def negamax(board, depth, alpha, beta, color):
    winner = board.check_winner()
    if winner == 'X':
        return color * (1000 - depth)
    elif winner == 'O':
        return color * (-1000 + depth)
    elif depth == 0:
        return color * evaluate(board.board)

    max_eval = -float('inf')
    for x in range(board.size):
        for y in range(board.size):
            if board.board[x][y] == '.':
                board.make_move(x, y)
                eval = -negamax(board, depth - 1, -beta, -alpha, -color)
                board.board[x][y] = '.'
                max_eval = max(max_eval, eval)
                alpha = max(alpha, eval)
                if alpha >= beta:
                    break
    return max_eval
