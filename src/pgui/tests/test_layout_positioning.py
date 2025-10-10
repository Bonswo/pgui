import pytest
from .. import *

def test_align_start():
    root = Widget(
        w1 := Widget(size=(50, 50), sizing=(0, 0)),
        w2 := Widget(size=(50, 50), sizing=(0, 0)),
        w3 := Widget(size=(50, 50), sizing=(0, 0)),
        size = (300, 300),
        direction = VERTICAL,
    )
    root.update()

    assert w1.top == 0
    assert w1.bottom == w2.top
    assert w2.bottom == w3.top

    root = Widget(
        w1 := Widget(size=(50, 50), sizing=(0, 0)),
        w2 := Widget(size=(50, 50), sizing=(0, 0)),
        w3 := Widget(size=(50, 50), sizing=(0, 0)),
        size = (300, 300),
        direction = HORIZONTAL,
    )
    root.update()

    assert w1.left == 0
    assert w1.right == w2.left
    assert w2.right == w3.left

def test_align_end():
    root = Widget(
        w1 := Widget(size=(50, 50), sizing=(0, 0)),
        w2 := Widget(size=(50, 50), sizing=(0, 0)),
        w3 := Widget(size=(50, 50), sizing=(0, 0)),
        size = (300, 300),
        direction = VERTICAL,
    )
    root.update()

    assert w3.bottom == root.height
    assert w3.top == w2.bottom
    assert w2.top == w1.bottom

    root = Widget(
        w1 := Widget(size=(50, 50), sizing=(0, 0)),
        w2 := Widget(size=(50, 50), sizing=(0, 0)),
        w3 := Widget(size=(50, 50), sizing=(0, 0)),
        size = (300, 300),
        direction = HORIZONTAL,
    )
    root.update()

    assert w3.right == root.width
    assert w3.left == w2.right
    assert w2.left == w1.right

def test_align_center():
    root = Widget(
        w1 := Widget(size=(50, 50), sizing=(0, 0)),
        w2 := Widget(size=(50, 50), sizing=(0, 0)),
        w3 := Widget(size=(50, 50), sizing=(0, 0)),
        size = (300, 300),
        direction = VERTICAL,
    )
    root.update()

    assert w2.centery == root.height // 2
    assert w1.bottom == w2.top
    assert w3.top == w2.bottom

    root = Widget(
        w1 := Widget(size=(50, 50), sizing=(0, 0)),
        w2 := Widget(size=(50, 50), sizing=(0, 0)),
        w3 := Widget(size=(50, 50), sizing=(0, 0)),
        size = (300, 300),
        direction = HORIZONTAL,
    )
    root.update()

    assert w2.centerx == root.width // 2
    assert w1.right == w2.left
    assert w3.left == w2.right
