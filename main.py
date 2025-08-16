import pygame as pg
from grid import *

pg.init()

clock = pg.time.Clock()
screen = pg.display.set_mode((640, 640))
pg.display.set_caption("Wave Function Collapse")
TILE_SCALE = 32

imagePathArray = Images.getStateArray()
images = {}
for img in imagePathArray:  # Initialise images in Dict[Path, ImageObject]
    i = pg.image.load(img.value)
    images[img] = i


def drawTile(tile: Tile, surface: pg.Surface):
    image = images[tile.finalState]
    # print(image)
    surface.blit(image, (tile.x * TILE_SCALE, tile.y * TILE_SCALE))


def draw(grid: Grid):
    for row in grid.tiles:
        for tile in row:
            if tile.collapsed: drawTile(tile, screen)


run = True
mainGrid = Grid(20)
# mainGrid.evaluate()
while run:
    if anyElement(flatten(mainGrid.tiles), lambda t: len(t.states) > 0):
        mainGrid.evalStep()
    draw(mainGrid)
    for event in pg.event.get():
        if event.type == pg.QUIT:
            run = False
        if event.type == pg.KEYDOWN and pg.key.get_pressed()[pg.K_SPACE]:
            mainGrid.reset()
            screen.fill((0, 0, 0))

    pg.display.flip()
    clock.tick(45)
