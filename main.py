# main.py

import pygame
import sys
from ai_gomoku import AI_Gomoku

# 初始化Pygame
pygame.init()

# 设置窗口大小和标题
size = width, height = 600, 600
black = 0, 0, 0
white = 255, 255, 255
screen = pygame.display.set_mode(size)
pygame.display.set_caption("五子棋")

# 设置棋盘参数
rows, cols = 15, 15
cell_size = width // cols

# 加载游戏
game = AI_Gomoku(size=15, depth=1)  # 搜索深度调整为1

def draw_board():
    screen.fill(white)
    for row in range(rows):
        pygame.draw.line(screen, black, (0, row * cell_size), (width, row * cell_size))
        pygame.draw.line(screen, black, (row * cell_size, 0), (row * cell_size, height))
    for x in range(rows):
        for y in range(cols):
            if game.board[x][y] == 'X':
                pygame.draw.circle(screen, black, (y * cell_size + cell_size // 2, x * cell_size + cell_size // 2), cell_size // 2 - 2)
            elif game.board[x][y] == 'O':
                pygame.draw.circle(screen, white, (y * cell_size + cell_size // 2, x * cell_size + cell_size // 2), cell_size // 2 - 2)
                pygame.draw.circle(screen, black, (y * cell_size + cell_size // 2, x * cell_size + cell_size // 2), cell_size // 2 - 2, 1)

draw_board()
pygame.display.flip()

# 主循环
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if game.player_turn == 'X':
                x, y = pygame.mouse.get_pos()
                row, col = y // cell_size, x // cell_size
                if game.make_move(row, col):
                    draw_board()
                    pygame.display.flip()
                    if game.check_winner():
                        print(f"Winner: {game.check_winner()}")
                        running = False
                    else:
                        game.think_and_make_move()  # 异步计算AI的最佳移动
                        pygame.time.wait(100)  # 等待一段时间确保异步计算开始
                        if game.check_winner():
                            print(f"Winner: {game.check_winner()}")
                            running = False

pygame.quit()
sys.exit()
#test
