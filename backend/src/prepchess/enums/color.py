from enum import IntEnum


class Color(IntEnum):
    """Enum for piece color."""

    WHITE = True
    BLACK = False

    def __invert__(self) -> Color:
        """Return the opposite color."""
        return Color(not self.value)
