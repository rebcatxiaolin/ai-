# gomoku.py

class Gomoku:
    def __init__(self, size=15):
        self.size = size
        self.board = [['.' for _ in range(size)] for _ in range(size)]
        self.player_turn = 'X'

    def print_board(self):
        for row in self.board:
            print(' '.join(row))

    def make_move(self, x, y):
        if self.board[x][y] == '.':
            self.board[x][y] = self.player_turn
            if self.player_turn == 'X':
                self.player_turn = 'O'
            else:
                self.player_turn = 'X'
            return True
        return False

    def check_winner(self):
        for x in range(self.size):
            for y in range(self.size):
                if self.board[x][y] != '.':
                    if self.check_direction(x, y, 1, 0) or \
                            self.check_direction(x, y, 0, 1) or \
                            self.check_direction(x, y, 1, 1) or \
                            self.check_direction(x, y, 1, -1):
                        return self.board[x][y]
        return None

    def check_direction(self, x, y, dx, dy):
        count = 0
        player = self.board[x][y]
        for _ in range(5):
            if 0 <= x < self.size and 0 <= y < self.size and self.board[x][y] == player:
                count += 1
            else:
                break
            x += dx
            y += dy
        return count == 5
