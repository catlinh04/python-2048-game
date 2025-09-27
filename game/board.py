import random
from game import config
from utils import helpers
class Board:
    def __init__(self, size = config.BOARD_SIZE):
        self.grid = [[0 for _ in range(size)] for _ in range(size)]

    def get_empty_cells(self):
        return [(r, c) for r in range(config.BOARD_SIZE) for c in range(config.BOARD_SIZE) if self.grid[r][c] == 0]

    def random_cell(self):
        cells = self.get_empty_cells()
        if len(cells) == 0:
            return False
        r, c = random.choice(cells)
        self.grid[r][c] = helpers.weighted_choice()
        return True

    def start(self, init = 2):
        for _ in range(init):
            self.random_cell()

    def has_move(self):
        if len(self.get_empty_cells()) != 0:
            return True
        row = len(self.grid)
        col = len(self.grid[0])
        for r in range(row):
            for c in range(col):
                v = self.grid[r][c]
                if r + 1 < row and self.grid[r+1][c] == v:
                    return True
                if c + 1 < col and self.grid[r][c+1] == v:
                    return True
        return False
