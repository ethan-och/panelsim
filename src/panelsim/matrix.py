import numpy as np

from .color import Color
from .framebuffer import FrameBuffer


class LedMatrix:
    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
        self.__framebuffer = FrameBuffer(width, height)

    def clear(self) -> None:
        self.__framebuffer.clear()

    def fill(self, color: Color) -> None:
        self.__framebuffer.fill(color)

    def set_pixel(self, x: int, y: int, color: Color) -> None:
        self.__framebuffer.set_pixel(x, y, color)

    def get_pixel(self, x: int, y: int) -> Color:
        return self.__framebuffer.get_pixel(x, y)

    @property
    def frame(self) -> np.ndarray:
        return self.__framebuffer.buffer
