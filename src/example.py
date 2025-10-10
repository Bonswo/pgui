import pygame as pg
pg.init()

import pgui
from typing import Any

window = pg.display.set_mode((1280, 720))
clock = pg.Clock()
fps = 60

root_style: dict[str, Any] = dict(
    size = window.get_size(),
    sizing = (0, 0),
    background_colour = (200, 200, 200),  # Added alpha channel
    align = pgui.CENTER,
    justify = pgui.CENTER,
)

root = pgui.Widget(
    pgui.Widget(size = (200, 100), background_colour=(200, 0, 0), sizing = (0, 0)),
    pgui.Widget(size = (300, 150), background_colour=(0, 200, 0), sizing = (0, 0)),
    pgui.Widget(size = (400, 200), background_colour=(0, 0, 200), sizing = (0, 0)),
    **root_style,
)
root.tick(window)
pgui.draw_surfaces(root)

while True:
    clock.tick(60)
    if pg.event.get(pg.QUIT, pump=False):
        exit()

    root.tick(window)

    pg.event.pump()
    pg.display.flip()
