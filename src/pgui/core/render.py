import pygame as pg
from ..widgets import Widget

def draw_surfaces(root: Widget):
    root.draw_surface()
    for child in root.children:
        draw_surfaces(child)
