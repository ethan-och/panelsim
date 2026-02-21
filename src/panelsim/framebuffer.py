import numpy as np

from .color import Color


class FrameBuffer:
    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
        self.buffer = np.zeros((height, width, 3), dtype=np.uint8)

    def clear(self) -> None:
        self.buffer[:] = 0

    def fill(self, color: Color) -> None:
        self.buffer[:, :] = color.to_tuple()

    def set_pixel(self, x: int, y: int, color: Color) -> None:
        if 0 <= x < self.width and 0 <= y < self.height:
            self.buffer[y, x] = color.to_tuple()

    def get_pixel(self, x: int, y: int) -> Color:
        r, g, b = self.buffer[y, x]

        return Color(int(r), int(g), int(b))

    def copy(self) -> "FrameBuffer":
        new_buffer = FrameBuffer(self.width, self.height)
        new_buffer.buffer = self.buffer.copy()

        return new_buffer
