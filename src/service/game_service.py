import random
from typing import Tuple, Optional
from src.types import (
    BoardState,
    Cell,
    CellPosition,
    CellState,
    CellValue,
    Difficulty,
    GameConfig,
    GameStatus,
    MoveResult,
    CellMove,
)
from src.config import DIFFICULTY_CONFIGS


def create_game(config: GameConfig) -> Tuple[BoardState, GameConfig]:
    difficulty_config = DIFFICULTY_CONFIGS[config.difficulty]
    board = initialize_board(
        rows=difficulty_config["rows"],
        cols=difficulty_config["cols"],
        mines=difficulty_config["mines"],
        seed=config.seed,
    )
    return board, config


def initialize_board(rows: int, cols: int, mines: int, seed: Optional[int] = None) -> BoardState:
    random.seed(seed)
    
    grid = []
    for r in range(rows):
        row = []
        for c in range(cols):
            position = CellPosition(row=r, col=c)
            cell = Cell(position=position, state=CellState.HIDDEN, value=CellValue.EMPTY)
            row.append(cell)
        grid.append(row)
    
    board = BoardState(grid=grid, rows=rows, cols=cols)
    board = _place_mines(board, mines, seed)
    board = _calculate_numbers(board)
    
    return board


def _place_mines(board: BoardState, mines: int, seed: Optional[int] = None) -> BoardState:
    random.seed(seed)
    total_cells = board.rows * board.cols
    mine_positions = set()
    
    while len(mine_positions) < mines:
        pos = random.randint(0, total_cells - 1)
        mine_positions.add(pos)
    
    grid = []
    for r in range(board.rows):
        row = []
        for c in range(board.cols):
            cell_idx = r * board.cols + c
            if cell_idx in mine_positions:
                cell = Cell(
                    position=CellPosition(row=r, col=c),
                    state=CellState.HIDDEN,
                    value=CellValue.MINE,
                )
            else:
                cell = board.grid[r][c]
            row.append(cell)
        grid.append(row)
    
    return BoardState(grid=grid, rows=board.rows, cols=board.cols)


def _calculate_numbers(board: BoardState) -> BoardState:
    grid = []
    for r in range(board.rows):
        row = []
        for c in range(board.cols):
            cell = board.grid[r][c]
            if cell.value == CellValue.MINE:
                row.append(cell)
            else:
                num_mines = count_adjacent_mines(board, CellPosition(row=r, col=c))
                if num_mines > 0:
                    value = CellValue.NUMBER
                else:
                    value = CellValue.EMPTY
                new_cell = Cell(
                    position=cell.position,
                    state=cell.state,
                    value=value,
                )
                row.append(new_cell)
        grid.append(row)
    
    return BoardState(grid=grid, rows=board.rows, cols=board.cols)


def get_neighbors(board: BoardState, position: CellPosition) -> list[CellPosition]:
    neighbors = []
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if dr == 0 and dc == 0:
                continue
            nr, nc = position.row + dr, position.col + dc
            if 0 <= nr < board.rows and 0 <= nc < board.cols:
                neighbors.append(CellPosition(row=nr, col=nc))
    return neighbors


def count_adjacent_mines(board: BoardState, position: CellPosition) -> int:
    neighbors = get_neighbors(board, position)
    count = 0
    for pos in neighbors:
        cell = board.grid[pos.row][pos.col]
        if cell.value == CellValue.MINE:
            count += 1
    return count


def reveal_flood(board: BoardState, position: CellPosition) -> BoardState:
    if board.grid[position.row][position.col].state != CellState.HIDDEN:
        return board
    
    grid = [row[:] for row in board.grid]
    queue = [position]
    
    while queue:
        pos = queue.pop(0)
        cell = grid[pos.row][pos.col]
        
        if cell.state == CellState.HIDDEN:
            grid[pos.row][pos.col] = Cell(
                position=cell.position,
                state=CellState.REVEALED,
                value=cell.value,
            )
            
            if cell.value == CellValue.EMPTY:
                for neighbor_pos in get_neighbors(board, pos):
                    neighbor_cell = grid[neighbor_pos.row][neighbor_pos.col]
                    if neighbor_cell.state == CellState.HIDDEN and neighbor_cell.value == CellValue.EMPTY:
                        queue.append(neighbor_pos)
                    elif neighbor_cell.state == CellState.HIDDEN and neighbor_cell.value == CellValue.NUMBER:
                        grid[neighbor_pos.row][neighbor_pos.col] = Cell(
                            position=neighbor_cell.position,
                            state=CellState.REVEALED,
                            value=neighbor_cell.value,
                        )
    
    return BoardState(grid=grid, rows=board.rows, cols=board.cols)


def make_move(board: BoardState, position: CellPosition) -> MoveResult:
    cell = board.grid[position.row][position.col]
    
    if cell.state != CellState.HIDDEN:
        return MoveResult(
            status=GameStatus.PLAYING,
            board=board,
            message="Cell already revealed or flagged",
        )
    
    if cell.value == CellValue.MINE:
        revealed_board = _reveal_all_mines(board)
        return MoveResult(
            status=GameStatus.LOST,
            board=revealed_board,
            message="Game over! You hit a mine.",
        )
    
    new_board = reveal_flood(board, position)
    
    if check_win(new_board):
        return MoveResult(
            status=GameStatus.WON,
            board=new_board,
            message="Congratulations! You won!",
        )
    
    return MoveResult(
        status=GameStatus.PLAYING,
        board=new_board,
        message=None,
    )


def _reveal_all_mines(board: BoardState) -> BoardState:
    grid = []
    for r in range(board.rows):
        row = []
        for c in range(board.cols):
            cell = board.grid[r][c]
            if cell.value == CellValue.MINE:
                row.append(Cell(
                    position=cell.position,
                    state=CellState.REVEALED,
                    value=cell.value,
                ))
            else:
                row.append(cell)
        grid.append(row)
    return BoardState(grid=grid, rows=board.rows, cols=board.cols)


def place_flag(board: BoardState, position: CellPosition) -> BoardState:
    cell = board.grid[position.row][position.col]
    
    if cell.state == CellState.HIDDEN:
        new_state = CellState.FLAGGED
    elif cell.state == CellState.FLAGGED:
        new_state = CellState.HIDDEN
    else:
        return board
    
    grid = [row[:] for row in board.grid]
    grid[position.row][position.col] = Cell(
        position=cell.position,
        state=new_state,
        value=cell.value,
    )
    
    return BoardState(grid=grid, rows=board.rows, cols=board.cols)


def check_win(board: BoardState) -> bool:
    for row in board.grid:
        for cell in row:
            if cell.value != CellValue.MINE and cell.state == CellState.HIDDEN:
                return False
    return True


def check_loss(board: BoardState) -> bool:
    for row in board.grid:
        for cell in row:
            if cell.value == CellValue.MINE and cell.state == CellState.REVEALED:
                return True
    return False
