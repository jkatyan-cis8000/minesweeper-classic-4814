import sys

from src.types.board import BoardState, CellPosition
from src.types.game import GameStatus, GameConfig, Difficulty, CellMove
from src.config.difficulty import DIFFICULTY_CONFIGS
from src.service.board_service import initialize_board, reveal_flood, count_adjacent_mines
from src.service.game_service import create_game, make_move, place_flag, check_win, check_loss
from src.ui.renderer import render_board


def parse_input(input_str: str) -> tuple[int, int, bool]:
    parts = input_str.strip().split()
    
    if len(parts) == 2:
        row = int(parts[0])
        col = int(parts[1])
        return row, col, False
    elif len(parts) == 3 and parts[0].lower() == 'f':
        row = int(parts[1])
        col = int(parts[2])
        return row, col, True
    else:
        raise ValueError("Invalid input format. Use 'r c' to reveal or 'f r c' to flag")


def handle_input(board: BoardState, move: CellMove) -> tuple[BoardState, bool]:
    if move.is_flag:
        new_board = place_flag(board, move.position)
        return new_board, False
    
    result = make_move(board, move.position)
    
    if check_loss(result.board):
        return result.board, True
    
    if check_win(result.board):
        return result.board, True
    
    return result.board, False


def play_game() -> None:
    print("Welcome to Minesweeper!")
    print("Select difficulty:")
    print("1. Beginner (9x9, 10 mines)")
    print("2. Intermediate (16x16, 40 mines)")
    print("3. Expert (30x16, 99 mines)")
    
    choice = input("Enter choice (1-3): ").strip()
    
    if choice == "1":
        difficulty = Difficulty.BEGINNER
    elif choice == "2":
        difficulty = Difficulty.INTERMEDIATE
    elif choice == "3":
        difficulty = Difficulty.EXPERT
    else:
        print("Invalid choice, defaulting to beginner")
        difficulty = Difficulty.BEGINNER
    
    config = GameConfig(difficulty=difficulty)
    
    board, config = create_game(config)
    
    game_over = False
    while not game_over:
        print(render_board(board))
        
        user_input = input("Enter move (row col) or (f row col) to flag: ")
        
        try:
            row, col, is_flag = parse_input(user_input)
            
            if row < 0 or row >= board.rows or col < 0 or col >= board.cols:
                print("Invalid position. Try again.")
                continue
            
            move = CellMove(position=CellPosition(row=row, col=col), is_flag=is_flag)
            board, game_over = handle_input(board, move)
            
        except ValueError as e:
            print(f"Error: {e}. Try again.")
        except KeyboardInterrupt:
            print("\nGame interrupted.")
            sys.exit(0)
    
    print(render_board(board, show_mines=True))
    
    if check_win(board):
        print("Congratulations! You won!")
    else:
        print("Game over! You hit a mine!")


if __name__ == "__main__":
    play_game()
