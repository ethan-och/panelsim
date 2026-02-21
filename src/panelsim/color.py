from dataclasses import dataclass


@dataclass(frozen=True)
class Color:
    r: int
    g: int
    b: int

    def clamp(self) -> "Color":
        return Color(
            min(255, max(0, self.r)),
            min(255, max(0, self.g)),
            min(255, max(0, self.b)),
        )

    def to_tuple(self) -> tuple[int, int, int]:
        return (self.r, self.g, self.b)
