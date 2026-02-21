import tkinter as tk

from .base import BaseRenderer
from ..matrix import LedMatrix


class GuiRenderer(BaseRenderer):
    def __init__(self, matrix: LedMatrix, pixel_size: int = 20) -> None:
        super().__init__(matrix)

        self.pixel_size = pixel_size

        self.root = tk.Tk()
        self.canvas = tk.Canvas(
            self.root,
            width=matrix.width * pixel_size,
            height=matrix.height * pixel_size,
            bg="black",
        )
        self.canvas.pack()

    def render_frame(self) -> None:
        self.canvas.delete("all")

        for y in range(self.matrix.height):
            for x in range(self.matrix.width):
                r, g, b = self.matrix.frame[y, x]
                color = f'#{r:02x}{g:02x}{b:02x}'

                self.canvas.create_rectangle(
                    x * self.pixel_size,
                    y * self.pixel_size,
                    (x + 1) * self.pixel_size,
                    (y + 1) * self.pixel_size,
                    fill=color,
                    outline="",
                )

        self.root.update()

    def run(self, fps: int = 30) -> None:
        delay = int(1000 / fps)

        def update() -> None:
            self.render_frame()
            self.root.after(delay, update)

        update()
        self.root.mainloop()
