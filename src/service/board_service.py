from typing import List, Optional
import random

from src.types.board import CellState, CellValue, CellPosition, Cell, BoardState


def initialize_board(rows: int, cols: int, mines: int, seed: Optional[int] = None) -> BoardState:
    if seed is not None:
        random.seed(seed)
    
    positions = [(r, c) for r in range(rows) for c in range(cols)]
    random.shuffle(positions)
    
    mine_positions = set(positions[:mines])
    
    grid: List[List[Cell]] = []
    for r in range(rows):
        row: List[Cell] = []
        for c in range(cols):
            position = CellPosition(row=r, col=c)
            if (r, c) in mine_positions:
                value = CellValue.MINE
            else:
                value = CellValue.EMPTY
            cell = Cell(position=position, state=CellState.HIDDEN, value=value)
            row.append(cell)
        grid.append(row)
    
    return BoardState(grid=grid, rows=rows, cols=cols)


def get_neighbors(board: BoardState, position: CellPosition) -> List[CellPosition]:
    neighbors: List[CellPosition] = []
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if dr == 0 and dc == 0:
                continue
            new_row = position.row + dr
            new_col = position.col + dc
            if 0 <= new_row < board.rows and 0 <= new_col < board.cols:
                neighbors.append(CellPosition(row=new_row, col=new_col))
    return neighbors


def count_adjacent_mines(board: BoardState, position: CellPosition) -> int:
    neighbors = get_neighbors(board, position)
    count = 0
    for neighbor in neighbors:
        cell = board.grid[neighbor.row][neighbor.col]
        if cell.value == CellValue.MINE:
            count += 1
    return count


def reveal_flood(board: BoardState, position: CellPosition) -> BoardState:
    new_grid = [row[:] for row in board.grid]
    to_reveal = [position]
    
    while to_reveal:
        current = to_reveal.pop()
        cell = new_grid[current.row][current.col]
        
        if cell.state != CellState.HIDDEN:
            continue
        
        if cell.value == CellValue.MINE:
            new_grid[current.row][current.col] = Cell(
                position=cell.position,
                state=CellState.REVEALED,
                value=cell.value
            )
            continue
        
        mine_count = count_adjacent_mines(board, current)
        
        if mine_count > 0:
            new_grid[current.row][current.col] = Cell(
                position=cell.position,
                state=CellState.REVEALED,
                value=CellValue.NUMBER
            )
        else:
            new_grid[current.row][current.col] = Cell(
                position=cell.position,
                state=CellState.REVEALED,
                value=CellValue.EMPTY
            )
            neighbors = get_neighbors(board, current)
            for neighbor in neighbors:
                neighbor_cell = board.grid[neighbor.row][neighbor.col]
                if neighbor_cell.state == CellState.HIDDEN:
                    to_reveal.append(neighbor)
    
    return BoardState(grid=new_grid, rows=board.rows, cols=board.cols)
