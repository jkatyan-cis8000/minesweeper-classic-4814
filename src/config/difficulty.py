from typing import Dict
from src.types import Difficulty


DIFFICULTY_CONFIGS: Dict[Difficulty, Dict] = {
    Difficulty.BEGINNER: {
        "rows": 9,
        "cols": 9,
        "mines": 10,
    },
    Difficulty.INTERMEDIATE: {
        "rows": 16,
        "cols": 16,
        "mines": 40,
    },
    Difficulty.EXPERT: {
        "rows": 16,
        "cols": 30,
        "mines": 99,
    },
}
