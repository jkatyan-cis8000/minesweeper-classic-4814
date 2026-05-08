# ARCHITECTURE.md

Written by team-lead before spawning teammates. This is the shared blueprint —
teammates read it to understand what they are building and how their module fits.
Update it when the structure changes; do not let it drift from the actual code.

## Module Structure

- src/types/__init__.py: Type definitions exported from types layer
- src/types/board.py: CellState, CellValue, BoardState, CellPosition
- src/types/game.py: Difficulty, GameStatus, GameConfig, MoveResult
- src/config/__init__.py: Configuration constants exported from config layer
- src/config/difficulty.py: Difficulty level configurations (beginner, intermediate, expert)
- src/config/constants.py: UI constants, visual representations, cell values
- src/service/__init__.py: Service layer exports
- src/service/game_service.py: Game logic - create game, make move, place flag, check win/loss
- src/service/board_service.py: Board operations - initialize, neighbors, mine placement
- src/ui/__init__.py: UI layer exports
- src/ui/cli.py: CLI interface - display board, parse user input, game loop
- src/ui/renderer.py: Board rendering functions - ASCII display, formatting

## Interfaces

### Types Layer (src/types/)

**board.py:**
- `CellState`: Enum - HIDDEN, REVEALED, FLAGGED
- `CellValue`: Enum - MINE, EMPTY, NUMBER(n) where n is count of adjacent mines
- `Cell`: NamedTuple - position: CellPosition, state: CellState, value: CellValue
- `BoardState`: NamedTuple - grid: List[List[Cell]], rows: int, cols: int
- `CellPosition`: NamedTuple - row: int, col: int

**game.py:**
- `Difficulty`: Enum - BEGINNER (9x9, 10 mines), INTERMEDIATE (16x16, 40 mines), EXPERT (30x16, 99 mines)
- `GameStatus`: Enum - PLAYING, WON, LOST
- `GameConfig`: NamedTuple - difficulty: Difficulty, seed: Optional[int] = None
- `MoveResult`: NamedTuple - status: GameStatus, board: BoardState, message: Optional[str] = None
- `CellMove`: NamedTuple - position: CellPosition, is_flag: bool

### Config Layer (src/config/)

**difficulty.py:**
- `DIFFICULTY_CONFIGS`: Dict[Difficulty, Dict] - Contains rows, cols, mines for each level

**constants.py:**
- `CELL_HIDDEN = "□"` or `"■"`
- `CELL_FLAGGED = "🚩"`
- `CELL_MINE = "💣"`
- `CELL_EMPTY = "·"`
- `COLORS`: Dict[int, str] - ANSI colors for numbers 1-8
- `BORDER_CHAR = "─"`
- `CORNER_CHAR = "┼"`

### Service Layer (src/service/)

**game_service.py:**
- `create_game(config: GameConfig) -> Tuple[BoardState, GameConfig]` - Initialize a new game
- `make_move(board: BoardState, position: CellPosition) -> MoveResult` - Uncover a cell
- `place_flag(board: BoardState, position: CellPosition) -> BoardState` - Toggle flag on a cell
- `check_win(board: BoardState) -> bool` - Check if game is won
- `check_loss(board: BoardState) -> bool` - Check if game is lost

**board_service.py:**
- `initialize_board(rows: int, cols: int, mines: int, seed: Optional[int] = None) -> BoardState` - Create empty board and place mines
- `get_neighbors(board: BoardState, position: CellPosition) -> List[CellPosition]` - Get valid neighbor positions
- `count_adjacent_mines(board: BoardState, position: CellPosition) -> int` - Count mines around a cell
- `reveal_flood(board: BoardState, position: CellPosition) -> BoardState` - Flood-fill reveal empty cells

### UI Layer (src/ui/)

**cli.py:**
- `parse_input(input_str: str) -> Tuple[int, int, bool]` - Parse "r c" or "f r c" format
- `play_game() -> None` - Main game loop
- `handle_input(board: BoardState, move: CellMove) -> Tuple[BoardState, bool]` - Process move, return (new_board, game_over)

**renderer.py:**
- `render_board(board: BoardState, show_mines: bool = False) -> str` - ASCII board display
- `format_cell(cell: Cell) -> str` - Format single cell for display
- `print_board(board: BoardState, show_mines: bool = False) -> None` - Print board to stdout

### Shared Contract

1. All services return `BoardState` objects that are trusted internally
2. UI layer parses user input into `CellMove` at the boundary
3. Game logic never re-validates - it trusts types from types layer
4. Difficulty determines board dimensions and mine count
5. Game state flows: UI parses → CellMove → GameService → BoardState → Renderer

## Shared Data Structures

```
CellState = Enum(HIDDEN, REVEALED, FLAGGED)
CellValue = Enum(MINE) | EMPTY | NUMBER(n)
Cell = (position: CellPosition, state: CellState, value: CellValue)
BoardState = (grid: List[List[Cell]], rows: int, cols: int)
Difficulty = Enum(BEGINNER, INTERMEDIATE, EXPERT)
GameStatus = Enum(PLAYING, WON, LOST)
GameConfig = (difficulty: Difficulty, seed: Optional[int])
MoveResult = (status: GameStatus, board: BoardState, message: Optional[str])
CellMove = (position: CellPosition, is_flag: bool)
```

## External Dependencies

- No external dependencies required
- Uses only Python standard library (enum, typing, random, sys)

## Layer Dependencies Diagram

```
types → config → repo → service → runtime → ui
                      ↑
                   providers

Note: repo is not used in this simple implementation (no data persistence)
Note: runtime is not used in this simple implementation (no lifecycle management)
Note: providers is not used in this simple implementation (no cross-cutting concerns)
```

For this Minesweeper implementation, we primarily use:
- `types` - Type definitions
- `config` - Difficulty settings, UI constants
- `service` - Game logic, board operations
- `ui` - CLI and rendering
