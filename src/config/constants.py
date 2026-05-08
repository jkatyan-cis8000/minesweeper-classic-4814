from typing import Dict

CELL_HIDDEN = "□"
CELL_FLAGGED = "🚩"
CELL_MINE = "💣"
CELL_EMPTY = "·"

COLORS: Dict[int, str] = {
    1: "\033[94m",
    2: "\033[92m",
    3: "\033[91m",
    4: "\033[95m",
    5: "\033[93m",
    6: "\033[96m",
    7: "\033[97m",
    8: "\033[90m",
}

BORDER_CHAR = "─"
CORNER_CHAR = "┼"
