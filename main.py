import pygame
from logic import MineSweeper

pygame.init()
row = 9
col = 9
mines = 9
game = MineSweeper(row, col, mines)

cell_size = 40
screen = pygame.display.set_mode((row * cell_size, col * cell_size))
pygame.display.set_caption("MineSweeper")
font = pygame.font.SysFont(None, 30)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            c, r = x//cell_size, y//cell_size
            if event.button == 1:
                game.open_grid(r, c)
                if game.is_mine(r,c):
                    print("Get a mine. You lose")
                    running = False
                elif game.is_win():
                    print("You win")
                    running = False
            elif event.button == 3:
                game.set_flag(r,c)

    screen.fill((200, 200, 200))
    for r in range(row):
        for c in range(col):
            rect = pygame.Rect(c*cell_size, r*cell_size, cell_size, cell_size)
            pygame.draw.rect(screen, (150, 150, 150), rect, 1)

            if game.visible[r][c]:
                color = (200, 200, 200)
            else:
                color = (100, 100, 100)

            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, (0, 0, 0), rect, 1)

            if game.visible[r][c]:
                if game.is_mine(r, c):
                    pygame.draw.circle(screen, (0, 0, 0), rect.center, cell_size // 3)
                else:
                    num = game.board[r][c]
                    if num > 0:
                        img = font.render(str(num), True, (0, 0, 255))
                        screen.blit(img, img.get_rect(center=rect.center))
            elif game.flags[r][c]:
                pygame.draw.circle(screen, (255, 0, 0), rect.center, cell_size // 3)

    pygame.display.flip()
pygame.quit()
