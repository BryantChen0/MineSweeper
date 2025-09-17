import random

class MineSweeper:
    def __init__(self, rows, columns, mines):
        self.rows = rows
        self.columns = columns
        self.mines = mines
        self.board = [[0 for _ in range(columns)] for _ in range(rows)]
        self.visible = [[False for _ in range(columns)] for _ in range(rows)]
        self.flags = [[False for _ in range(columns)] for _ in range(rows)]
        self.first_click = True

    def init_board(self, safe_x, safe_y):
        mines_need = self.mines
        i = 0
        while (i < mines_need):
            x = random.randint(0, self.rows - 1)
            y = random.randint(0, self.columns - 1)
            if (self.board[x][y] != -1) and not (abs(x - safe_x) <= 1 and abs(y - safe_y) <= 1):
                self.board[x][y] = -1
                i += 1
                for dx in [-1, 0, 1]:
                    for dy in [-1, 0, 1]:
                        if dx == 0 and dy == 0:
                            continue
                        nx = x + dx
                        ny = y + dy
                        if (0 <= nx < self.rows) and (0 <= ny < self.columns):
                            if self.board[nx][ny] != -1:
                                self.board[nx][ny] += 1

    def open_grid(self, x, y):
        if self.first_click:
            self.init_board(x,y)
            self.first_click = False
        if self.visible[x][y]:
            return
        if self.is_mine(x,y):
            return
        self.visible[x][y] = True
        if self.board[x][y] == 0:
            for dx in [-1, 0, 1]:
                for dy in [-1, 0, 1]:
                    if dx == 0 and dy == 0:
                        continue
                    nx = x + dx
                    ny = y + dy
                    if (0 <= nx < self.rows) and (0 <= ny < self.columns):
                        if not self.visible[nx][ny]:
                            self.open_grid(nx, ny)

    def set_flag(self, x, y):
        if not self.visible[x][y]:
            self.flags[x][y] = not self.flags[x][y]

    def is_mine(self, x, y):
        return self.board[x][y] == -1

    def is_win(self):
        for x in range(self.rows):
            for y in range(self.columns):
                if (self.board[x][y] != -1) and (not self.visible[x][y]):
                    return False
        return True
