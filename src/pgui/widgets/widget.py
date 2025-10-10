import pygame as pg
from ..constants import *

class TextContent:
    def __init__(
            self,
            text: str = "",
            font: str | pg.Font | None = None,
            font_size: int = 16,
            colour: tuple[int, int, int] | tuple[int, int, int, int] = (0, 0, 0)
            ):

        if isinstance(font, pg.Font):
            self.font = font
            self.font_path = None
        else:
            self.font = pg.font.Font(font, font_size)
            self.font_path = font

        self.text = text
        self.font_path = font
        self.font_size = font_size
        self.colour = colour
        self.rendered_text = self.font.render(self.text, True, self.colour)

    def set_text(self, text: str):
        self.text = text
        self.rendered_text = self.font.render(self.text, True, self.colour)

    def set_font(self, font: str | None, size: int):
        self.font_path = font
        self.font_size = size
        self.font = pg.font.Font(font, size)
        self.rendered_text = self.font.render(self.text, True, self.colour)

    def set_colour(self, colour: tuple[int, int, int]):
        self.colour = colour
        self.rendered_text = self.font.render(self.text, True, self.colour)

class Widget:
    """The base widget class. All widgets inherit from this class."""
    def __init__(
            self,
            *args,
            position: tuple[int, int] = (0, 0),
            size: tuple[int, int] = (0, 0),
            visible: bool = True,
            enabled: bool = True,
            id: int = -1,
            children: list["Widget"] | None = None,
            parent: "Widget | None" = None,
            ## Layout args
            layout: int = FLEX,
            padding: tuple[int, int, int, int] = (0, 0, 0, 0),
            gap: int = 0,
            direction: int = VERTICAL,
            sizing: tuple[int, int] = (-1, -1),
            align: int = START,
            justify: int = START,
            background_colour: tuple[int, int, int, int] | tuple[int, int, int] = (0, 0, 0, 0),
            ## Content args
            text: str = "",
            font: str | None = None, # Font stores path

            **kwargs
            ):
        if all([isinstance(x, Widget) for x in args]) and not children:
            children = list(args) # Temporary way to allow children to be passed as positional args

        if children is None:
            children = []

        ### Widget info
        self.rect = pg.FRect(position, size)
        self.enabled = enabled
        self.id = id
        self._debug = False
        self.parent = parent
        self.children = children

        ### Layout properties
        self.layout = layout
        self.padding = padding
        self.sizing = sizing # Take up (w, h) proportion of space. If 0, fixed sizing. If -1, wrap contents
        self.gap = gap
        self.align = align
        self.justify = justify
        ## Flex layout properties
        self.direction = direction
        self.preferred_size = size
        ## Grid layout properties

        ### Style
        self.background_colour = background_colour

        ### Rendering
        self.visible = visible
        self.surface = pg.Surface(self.rect.size, pg.SRCALPHA)

        ###
        for child in self.children:
            child.parent = self


    def tick(self, window: pg.Surface):
        # TODO: event handling
        self.update()
        self.render(window)


    def update(self):
        self._set_width()
        self._grow_width()
        self._set_height()
        self._grow_height()
        self._position()


    def _set_width(self):
        """Recursively set width of children."""
        for child in self.children:
            child._set_width()

        if self.sizing[0] == -1: # Shrink to fit contents
            if self.direction == HORIZONTAL:
                child_widths = sum([c.width for c in self.children]) + self.gap * (len(self.children) - 1)
            else:
                child_widths  = max([c.width for c in self.children], default=0)

            layout_extras = self.padding_left + self.padding_right
            self.width = child_widths + layout_extras
        elif self.sizing[0] > 0:
            self.width = 0 # Set to 0 to grow later


    def _set_height(self):
        """Recursively set height of children."""
        for child in self.children:
            child._set_height()

        if self.sizing[1] == -1: # Shrink to fit contents
            if self.direction == VERTICAL:
                child_heights = sum([c.height for c in self.children]) + self.gap * (len(self.children) - 1)
            else:
                child_heights  = max([c.height for c in self.children], default=0)

            layout_extras = self.padding_top + self.padding_bottom
            self.height = child_heights + layout_extras
        elif self.sizing[1] > 0:
            self.height = 0 # Set to 0 to grow later


    def _grow_width(self):
        if not self.children:
            return

        if self.direction == VERTICAL:
            for child in self.children:
                if child.sizing[0] > 0:
                    child.width = self.width - self.padding_left - self.padding_right
        else:
            to_grow: list["Widget"] = []
            num_partitions = 0
            remaining_space = self.width - sum([c.width for c in self.children])\
                - self.padding_left - self.padding_right - self.gap * (len(self.children) - 1)

            for child in self.children:
                if child.sizing[0] > 0:
                    to_grow.append(child)
                    num_partitions += child.sizing[0]
                    # Add back child width to remaining space in-case it was not 0
                    remaining_space += child.width

            # TODO: Handle minimum width constraints

            # While there is space to redistribute, and there are children that haven't hit
            # size constraints:
            # Set that child to min(max_width, target_width) and remove from to_grow
            while remaining_space > 0 and to_grow:
                space_used = 0
                for child in to_grow:
                    target = child.sizing[0] * remaining_space / num_partitions
                    child.width = target
                    space_used += target
                    # Children can grow larger than their initial target if another child
                    # hits a max width constraint
                    # TODO: Implement max width constraint

                if space_used == 0:
                    break

                remaining_space -= space_used

        for child in self.children:
            child._grow_width()


    def _grow_height(self):
        if not self.children:
            return

        if self.direction == HORIZONTAL:
            for child in self.children:
                if child.sizing[1] > 0:
                    child.height = self.height - self.padding_top - self.padding_bottom
        else:
            to_grow: list["Widget"] = []
            num_partitions = 0
            remaining_space = self.height - sum([c.height for c in self.children])\
                - self.padding_top - self.padding_bottom # TODO: Add gaps
            for child in self.children:
                if child.sizing[1] > 0:
                    to_grow.append(child)
                    num_partitions += child.sizing[1]
                    # Add back child height to remaining space in-case it was not 0
                    remaining_space += child.height

            # TODO: Handle minimum height constraints

            # While there is space to redistribute, and there are children that haven't hit
            # size constraints:
            # Set that child to min(max_height, target_height) and remove from to_grow
            while remaining_space > 0 and to_grow:
                space_used = 0
                for child in to_grow:
                    target = child.sizing[1] * remaining_space / num_partitions
                    child.height = target
                    space_used += target
                    # Children can grow larger than their initial target if another child
                    # hits a max height constraint
                    # TODO: Implement max height constraint

                if space_used == 0:
                    break

                remaining_space -= space_used

        for child in self.children:
            child._grow_height()


    def _position(self):
        self._align()
        self._justify()
        for child in self.children:
            child._position()


    def _align(self):
        if self.align == START:
            if self.direction == VERTICAL:
                for child in self.children:
                    child.left = self.padding_left
            elif self.direction == HORIZONTAL:
                for child in self.children:
                    child.top = self.padding_top

        elif self.align == END:
            if self.direction == VERTICAL:
                for child in self.children:
                    child.right = self.right - self.padding_right
            elif self.direction == HORIZONTAL:
                for child in self.children:
                    child.bottom = self.bottom - self.padding_bottom

        elif self.align == CENTER:
            if self.direction == VERTICAL:
                for child in self.children:
                    child.centerx = self.centerx
            elif self.direction == HORIZONTAL:
                for child in self.children:
                    child.centery = self.centery


    def _justify(self):
        if self.justify == START:
            if self.direction == VERTICAL:
                current_y = self.padding_top
                for child in self.children:
                    child.top = current_y
                    current_y += child.height + self.gap
            elif self.direction == HORIZONTAL:
                current_x = self.padding_left
                for child in self.children:
                    child.left = current_x
                    current_x += child.width + self.gap

        elif self.justify == END:
            if self.direction == VERTICAL:
                current_y = self.height - self.padding_bottom
                for child in reversed(self.children):
                    child.bottom = current_y
                    current_y -= child.height + self.gap
            elif self.direction == HORIZONTAL:
                current_x = self.width - self.padding_right
                for child in reversed(self.children):
                    child.right = current_x
                    current_x -= child.width + self.gap

        elif self.justify == CENTER:
            if self.direction == VERTICAL:
                total_height = sum([c.height for c in self.children]) + self.gap * (len(self.children) - 1)
                current_y = (self.height - total_height) / 2
                for child in self.children:
                    child.top = current_y
                    current_y += child.height + self.gap
            elif self.direction == HORIZONTAL:
                total_width = sum([c.width for c in self.children]) + self.gap * (len(self.children) - 1)
                current_x = (self.width - total_width) / 2
                for child in self.children:
                    child.left = current_x
                    current_x += child.width + self.gap

        elif self.justify == SPACE_BETWEEN:
            if self.direction == VERTICAL:
                current_y = self.padding_top
                total_height = self.height - self.padding_top - self.padding_bottom
                space_between = total_height - sum(c.height for c in self.children)
                space_between = max(0, space_between // (len(self.children) - 1)) if len(self.children) > 1 else 0
                for child in self.children:
                    child.top = current_y
                    current_y += child.height + space_between
            elif self.direction == HORIZONTAL:
                current_x = self.padding_left
                total_width = self.width - self.padding_left - self.padding_right
                space_between = total_width - sum(c.width for c in self.children)
                space_between = max(0, space_between // (len(self.children) - 1)) if len(self.children) > 1 else 0
                for child in self.children:
                    child.left = current_x
                    current_x += child.width + space_between

        elif self.justify == SPACE_AROUND:
            if self.direction == VERTICAL:
                total_height = self.height - self.padding_top - self.padding_bottom
                space_around = total_height - sum(c.height for c in self.children)
                space_around = max(0, space_around // (len(self.children))) if len(self.children) > 0 else 0
                current_y = self.padding_top + space_around // 2
                for child in self.children:
                    child.top = current_y
                    current_y += child.height + space_around
            elif self.direction == HORIZONTAL:
                total_width = self.width - self.padding_left - self.padding_right
                space_around = total_width - sum(c.width for c in self.children)
                space_around = max(0, space_around // (len(self.children))) if len(self.children) > 0 else 0
                current_x = self.padding_left + space_around // 2
                for child in self.children:
                    child.left = current_x
                    current_x += child.width + space_around


    def _cascade_debug(self):
        self._debug = True
        for child in self.children:
            child._cascade_debug()


    def _cascade_debug_off(self):
        self._debug = False
        for child in self.children:
            child._cascade_debug_off()


    def draw_surface(self):
        if self.surface.get_size() != self.rect.size:
            self.surface = pg.Surface(self.rect.size, pg.SRCALPHA)
        self.surface.fill(self.background_colour)
        pg.draw.rect(self.surface, self.background_colour, (0, 0, self.width, self.height))


    def render(self, screen: pg.Surface):
        # TODO: Optimize rendering by only redrawing if necessary
        # TODO: Cache surface images and flatten to parent surface if possible
        if self.visible:
            screen.blit(self.surface, self.rect.topleft)
            if self._debug:
                pg.draw.rect(screen, (255, 0, 0), self.rect, 1)
            for child in self.children:
                child.render(screen)

    ### PROPERTIES
    @property
    def centerx(self):
        return self.rect.centerx

    @centerx.setter
    def centerx(self, value):
        self.rect.centerx = value

    @property
    def centery(self):
        return self.rect.centery

    @centery.setter
    def centery(self, value):
        self.rect.centery = value

    @property
    def center(self):
        return self.rect.center

    @center.setter
    def center(self, value):
        self.rect.center = value

    @property
    def left(self):
        return self.rect.left

    @left.setter
    def left(self, value):
        self.rect.left = value

    @property
    def right(self):
        return self.rect.right

    @right.setter
    def right(self, value):
        self.rect.right = value

    @property
    def top(self):
        return self.rect.top

    @top.setter
    def top(self, value):
        self.rect.top = value

    @property
    def bottom(self):
        return self.rect.bottom

    @bottom.setter
    def bottom(self, value):
        self.rect.bottom = value

    @property
    def size(self):
        return self.rect.size

    @property
    def preferred_width(self):
        return self.preferred_size[0]

    @property
    def preferred_height(self):
        return self.preferred_size[1]

    @property
    def fixed_width(self):
        return self.sizing[0] == 0

    @property
    def fixed_height(self):
        return self.sizing[1] == 0

    @property
    def padding_top(self):
        return self.padding[0]

    @property
    def padding_left(self):
        return self.padding[1]

    @property
    def padding_bottom(self):
        return self.padding[2]

    @property
    def padding_right(self):
        return self.padding[3]

    @property
    def shrink_width(self):
        return self.sizing[0] == -1

    @property
    def shrink_height(self):
        return self.sizing[1] == -1

    @property
    def width(self):
        return self.rect.width

    @width.setter
    def width(self, value):
        self.rect.width = value

    @property
    def height(self):
        return self.rect.height

    @height.setter
    def height(self, value):
        self.rect.height = value

    @property
    def pos(self):
        return self.rect.topleft

    @pos.setter
    def pos(self, value):
        self.rect.topleft = value

    @property
    def x(self):
        return self.rect.x

    @x.setter
    def x(self, value):
        self.rect.x = value

    @property
    def y(self):
        return self.rect.y

    @y.setter
    def y(self, value):
        self.rect.y = value

    #########
