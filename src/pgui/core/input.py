import pygame as pg

mpos = pg.Vector2(pg.mouse.get_pos())

def update():
    mpos.update(pg.mouse.get_pos())
