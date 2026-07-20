# Keep this exactly as 'chess' - this is the official library name
import chess

# Initialize the board brains using the official library
board = chess.Board()

print("Welcome to Python Chess!")
print("Type your moves in standard format (e.g., e2e4, g1f3)")
print("Type 'exit' to quit the game.\n")

while not board.is_game_over():
    print(board)
    print("\n" + "="*20 + "\n")
    
    move_input = input("Enter your move: ").strip()
    
    if move_input.lower() == 'exit':
        print("Thanks for playing!")
        break
        
    try:
        move = chess.Move.from_uci(move_input)
        if move in board.legal_moves:
            board.push(move)
        else:
            print("❌ That is an illegal chess move! Try again.")
    except ValueError:
        print("❌ Invalid input format. Use style like 'e2e4'.")

if board.is_game_over():
    print("Game Over!")
    print(f"Result: {board.result()}")