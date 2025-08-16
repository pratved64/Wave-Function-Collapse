from enum import Enum
from utils import *
import random


class Direction(Enum):
    LEFT = 0
    RIGHT = 1
    UP = 2
    DOWN = 3


class Images(Enum):
    TILE1 = "Assets/WFC/sprite_0.png"
    TILE2 = "Assets/WFC/sprite_1.png"
    TILE3 = "Assets/WFC/sprite_2.png"
    TILE4 = "Assets/WFC/sprite_3.png"
    TILE5 = "Assets/WFC/sprite_4.png"

    @classmethod
    def getStateArray(cls):
        return [Images.TILE1, Images.TILE2, Images.TILE3, Images.TILE4, Images.TILE5]


class Tile:
    def __init__(self, x, y, rot):
        self.x = x
        self.y = y
        self.rot = rot
        self.states = Images.getStateArray()
        self.finalState = None
        self.collapsed = False

    def __repr__(self):
        return f"Tile at ({self.x}, {self.y})"

    def __str__(self):
        return str(self.finalState)


TILE_RULES = {
    Images.TILE1: {
        Direction.LEFT: [Images.TILE2, Images.TILE3, Images.TILE4, Images.TILE5],
        Direction.RIGHT: [Images.TILE3, Images.TILE4],
        Direction.UP: [Images.TILE4, Images.TILE5],
        Direction.DOWN: [Images.TILE2, Images.TILE3, Images.TILE4]
    },
    Images.TILE2: {
        Direction.LEFT: [Images.TILE2, Images.TILE3, Images.TILE4, Images.TILE5],
        Direction.RIGHT: [Images.TILE1, Images.TILE2, Images.TILE4, Images.TILE5],
        Direction.UP: [Images.TILE1, Images.TILE2, Images.TILE3, Images.TILE4],
        Direction.DOWN: [Images.TILE2, Images.TILE3, Images.TILE4]
    },
    Images.TILE3: {
        Direction.LEFT: [Images.TILE1, Images.TILE4],
        Direction.RIGHT: [Images.TILE1, Images.TILE2, Images.TILE4, Images.TILE5],
        Direction.UP: [Images.TILE1, Images.TILE2, Images.TILE3, Images.TILE4],
        Direction.DOWN: [Images.TILE2, Images.TILE3, Images.TILE4]
    },
    Images.TILE4: {
        Direction.LEFT: [Images.TILE1, Images.TILE2, Images.TILE3, Images.TILE4, Images.TILE5],
        Direction.RIGHT: [Images.TILE1, Images.TILE2, Images.TILE3, Images.TILE4, Images.TILE5],
        Direction.UP: [Images.TILE1, Images.TILE2, Images.TILE3, Images.TILE4, Images.TILE5],
        Direction.DOWN: [Images.TILE1, Images.TILE2, Images.TILE3, Images.TILE4, Images.TILE5]
    },
    Images.TILE5: {
        Direction.LEFT: [Images.TILE2, Images.TILE3, Images.TILE4],
        Direction.RIGHT: [Images.TILE1, Images.TILE2, Images.TILE4],
        Direction.UP: [Images.TILE4],
        Direction.DOWN: [Images.TILE1, Images.TILE4]
    }
}


class Grid:
    def __init__(self, size):
        self.size = size
        self.tiles = [[Tile(i, j, 0) for i in range(size)] for j in range(size)]

    def __repr__(self):
        s = ""
        for row in self.tiles:
            for col in row:
                s += str(col)
                s += " "
            s += "\n"
        return s

    def reset(self):
        self.tiles = [[Tile(i, j, 0) for i in range(self.size)] for j in range(self.size)]

    def evaluate(self):
        # Flatten 2D List to 1D
        flatTiles = [t for arr in self.tiles for t in arr]

        while anyElement(flatTiles, lambda t: len(t.states) > 0):
            # Collapse tile with the least entropy
            i, j = getMinimumEntropy(flatTiles)
            collapseTile = self.tiles[i][j]
            collapseTile.finalState = random.choice(collapseTile.states) if len(collapseTile.states) > 1 else \
                collapseTile.states[0]
            collapseTile.states = []
            collapseTile.collapsed = True

            # Propagate to its neighbours
            if j > 0:
                Grid.collapse(self.tiles[i][j - 1], collapseTile, Direction.LEFT)
            if j < self.size - 1:
                Grid.collapse(self.tiles[i][j + 1], collapseTile, Direction.RIGHT)
            if i > 0:
                Grid.collapse(self.tiles[i - 1][j], collapseTile, Direction.UP)
            if i < self.size - 1:
                Grid.collapse(self.tiles[i + 1][j], collapseTile, Direction.DOWN)

    def evalStep(self):
        flatTiles = [t for arr in self.tiles for t in arr]
        i, j = getMinimumEntropy(flatTiles)
        collapseTile = self.tiles[i][j]
        collapseTile.finalState = random.choice(collapseTile.states) if len(collapseTile.states) > 1 else \
            collapseTile.states[0]
        collapseTile.states = []
        collapseTile.collapsed = True

        # Propagate to its neighbours
        if j > 0:
            Grid.collapse(self.tiles[i][j - 1], collapseTile, Direction.LEFT)
        if j < self.size - 1:
            Grid.collapse(self.tiles[i][j + 1], collapseTile, Direction.RIGHT)
        if i > 0:
            Grid.collapse(self.tiles[i - 1][j], collapseTile, Direction.UP)
        if i < self.size - 1:
            Grid.collapse(self.tiles[i + 1][j], collapseTile, Direction.DOWN)

    @staticmethod
    def collapse(dest: Tile, source: Tile, destDir: Direction):
        states = TILE_RULES[source.finalState][destDir]
        allowedStates = intersect(states, dest.states)
        dest.states = allowedStates


if __name__ == "__main__":
    '''grid = Grid(10)
    print(grid)
    grid.evaluate()
    print(grid)'''
