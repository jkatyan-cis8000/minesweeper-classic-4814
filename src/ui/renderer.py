from src.types import BoardState, Cell, CellState, CellValue


CELL_HIDDEN = "□"
CELL_FLAGGED = "🚩"
CELL_MINE = "💣"
CELL_EMPTY = "·"

COLORS = {
    1: "\033[94m",  # Blue
    2: "\033[92m",  # Green
    3: "\033[91m",  # Red
    4: "\033[95m",  # Purple
    5: "\033[93m",  # Yellow
    6: "\033[96m",  # Cyan
    7: "\033[90m",  # Gray
    8: "\033[97m",  # White
}

COLOR_RESET = "\033[0m"

BORDER_CHAR = "─"
CORNER_CHAR = "┼"


def format_cell(cell: Cell) -> str:
    if cell.state == CellState.HIDDEN:
        return CELL_HIDDEN
    elif cell.state == CellState.FLAGGED:
        return CELL_FLAGGED
    elif cell.value == CellValue.MINE:
        return CELL_MINE
    elif cell.value == CellValue.EMPTY:
        return CELL_EMPTY
    elif isinstance(cell.value, int):
        return str(cell.value)
        return str(cell.count)


def render_board(board: BoardState, show_mines: bool = False) -> str:
    lines = []
    
    header = "  "
    for c in range(board.cols):
        header += f" {c % 10}"
    lines.append(header)
    
    for r in range(board.rows):
        row_line = f"{r % 10}"
        for c in range(board.cols):
            cell = board.grid[r][c]
            if cell.value == CellValue.MINE and not show_mines and cell.state != CellState.REVEALED:
                row_line += f" {CELL_HIDDEN}"
            else:
                formatted = format_cell(cell)
                row_line += f" {formatted}"
        lines.append(row_line)
    
    return "\n".join(lines)


def print_board(board: BoardState, show_mines: bool = False) -> None:
    print(render_board(board, show_mines))
