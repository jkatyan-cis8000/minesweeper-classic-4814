from enum import Enum
from typing import NamedTuple, Optional


class Difficulty(Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    EXPERT = "expert"


class GameStatus(Enum):
    PLAYING = "playing"
    WON = "won"
    LOST = "lost"


class GameConfig(NamedTuple):
    difficulty: Difficulty
    seed: Optional[int] = None


class MoveResult(NamedTuple):
    status: GameStatus
    board: "BoardState"
    message: Optional[str] = None


class CellMove(NamedTuple):
    position: "CellPosition"
    is_flag: bool
