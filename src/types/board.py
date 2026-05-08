from enum import Enum
from typing import NamedTuple, List


class CellState(Enum):
    HIDDEN = "hidden"
    REVEALED = "revealed"
    FLAGGED = "flagged"


class CellValue(Enum):
    MINE = "mine"
    EMPTY = "empty"
    NUMBER = "number"


class CellPosition(NamedTuple):
    row: int
    col: int


class Cell(NamedTuple):
    position: CellPosition
    state: CellState
    value: CellValue | int


class BoardState(NamedTuple):
    grid: List[List[Cell]]
    rows: int
    cols: int
