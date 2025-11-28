# ai_gomoku.py

from gomoku import Gomoku
from search_algorithms import alpha_beta
import threading


class AI_Gomoku(Gomoku):
    def __init__(self, size=15, depth=1):  # 将搜索深度调整为1
        super().__init__(size)
        self.depth = depth
        self.is_thinking = False

    def think_and_make_move(self):
        if not self.is_thinking:
            self.is_thinking = True
            threading.Thread(target=self.make_best_move).start()

    def make_best_move(self):
        best_score = -float('inf')
        move = None
        for x in range(self.size):
            for y in range(self.size):
                if self.board[x][y] == '.':
                    self.make_move(x, y)
                    score = alpha_beta(self, self.depth - 1, -float('inf'), float('inf'), False)
                    self.board[x][y] = '.'
                    if score > best_score:
                        best_score = score
                        move = (x, y)
        if move:
            self.make_move(move[0], move[1])
        self.is_thinking = False
