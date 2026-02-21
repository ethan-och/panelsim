from abc import ABC, abstractmethod

from ..matrix import LedMatrix


class BaseRenderer(ABC):
    def __init__(self, matrix: LedMatrix) -> None:
        self.matrix = matrix

    @abstractmethod
    def render_frame(self) -> None:
        pass
