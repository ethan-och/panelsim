import imageio
from PIL import Image

from .base import BaseRenderer
from ..matrix import LedMatrix


class GifRenderer(BaseRenderer):
    def __init__(self, matrix: LedMatrix, output_path: str) -> None:
        super().__init__(matrix)

        self.output_path = output_path
        self.frames = []

    def capture_frame(self) -> None:
        img = Image.fromarray(self.matrix.frame).resize((self.matrix.width * 10, self.matrix.height * 10))
        self.frames.append(img)

    def render_frame(self, fps: int = 30) -> None:
        duration = len(self.frames) / fps

        imageio.mimsave(
            self.output_path,
            self.frames,
            duration=duration,
        )
