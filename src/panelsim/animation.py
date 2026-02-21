import time
from typing import Callable

from .matrix import LedMatrix


class Animation:
    def __init__(self, matrix: LedMatrix, update_func: Callable[[LedMatrix, float], None]) -> None:
        self.matrix = matrix
        self.__update_func = update_func

    def run(self, duration: float, fps: int = 30) -> None:
        start_time = time.time()
        delay = 1 / fps

        while True:
            now_time = time.time()
            elapsed_time = now_time - start_time

            if elapsed_time > duration:
                break

            self.__update_func(self.matrix, elapsed_time)
            time.sleep(delay)
