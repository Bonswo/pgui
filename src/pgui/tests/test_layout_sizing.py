import pytest
from .. import *

def test_shrink_width():
    root = Widget(
        size = (100, 0),
        sizing = (-1, 0),
        children = [Widget(size=(50, 0), sizing=(0, 0))]
    )
    root.update()

    assert root.width == 50

def test_shrink_height():
    root = Widget(
        size = (0, 100),
        sizing = (0, -1),
        children = [Widget(size=(0, 50), sizing=(0, 0))]
    )
    root.update()

    assert root.height == 50

def test_shrink():
    root = Widget(
        size = (100, 100),
        sizing = (-1, -1),
        children = [Widget(size=(50, 50), sizing=(0, 0))]
    )
    root.update()

    assert root.size == (50, 50)

def test_grow_width():
    root = Widget(
        w := Widget(sizing = (1, 0)),
        size = (100, 0),
        sizing = (0, 0)
    )
    root.update()
    assert w.width == root.width

def test_grow_width_multiple():
    root = Widget(
        w1 := Widget(sizing = (1, 0)),
        w2 := Widget(sizing = (1, 0)),
        size = (100, 0),
        sizing = (0, 0),
        direction = HORIZONTAL
    )
    root.update()
    assert w1.width == 50
    assert w2.width == 50

def test_grow_width_uneven():
    root = Widget(
        w1 := Widget(sizing = (2, 0)),
        w2 := Widget(sizing = (2, 0)),
        w3 := Widget(sizing = (1, 0)),
        size = (100, 0),
        sizing = (0, 0),
        direction = HORIZONTAL
    )
    root.update()
    assert w1.width == w2.width
    assert w1.width == w3.width * 2

def test_grow_width_vertical_container():
    root = Widget(
        w1 := Widget(sizing = (1, 0)),
        w2 := Widget(sizing = (1, 0)),
        size = (100, 0),
        sizing = (0, 0)
    )
    root.update()
    assert w1.width == 100
    assert w2.width == 100

def test_grow_height():
    root = Widget(
        w := Widget(sizing = (0, 1)),
        size = (0, 100),
        sizing = (0, 0),
        direction = VERTICAL
    )
    root.update()
    assert w.height == root.height

def test_grow_height_multiple():
    root = Widget(
        w1 := Widget(sizing = (0, 1)),
        w2 := Widget(sizing = (0, 1)),
        size = (0, 100),
        sizing = (0, 0),
        direction = VERTICAL
    )
    root.update()
    assert w1.height == w2.height == 0.5 * root.height

def test_grow_height_uneven():
    root = Widget(
        w1 := Widget(sizing = (0, 2)),
        w2 := Widget(sizing = (0, 2)),
        w3 := Widget(sizing = (0, 1)),
        size = (0, 100),
        sizing = (0, 0),
        direction = VERTICAL
    )
    root.update()
    assert w1.height == w2.height == 2 * w3.height

def test_grow():
    root = Widget(
        w1 := Widget(sizing = (1, 1)),
        size = (100, 100),
        sizing = (0, 0),
        direction = VERTICAL
    )
    root.update()
    assert w1.size == root.size

def test_grow_nested():
    root = Widget(
        w1 := Widget(
            w2 := Widget(sizing = (1, 1)),
            w3 := Widget(sizing = (1, 0), size = (0, 50)),
            sizing = (0, 1),
            size = (50, 0),
            direction = HORIZONTAL
        ),
        size = (100, 100),
        sizing = (0, 0),
        direction = VERTICAL
    )
    root.update()
    assert w1.size == (50, 100)
    assert w2.size == (25, 100)
    assert w3.size == (25, 50)

def test_wrap_text():
    pytest.skip("Not Implemented")
