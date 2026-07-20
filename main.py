import pygame
import sys
import chess

# Initialize Pygame
pygame.init()

# Game Constants
WIDTH, HEIGHT = 600, 600
ROWS, COLS = 8, 8
SQUARE_SIZE = WIDTH // COLS

# Colors
LIGHT_SQUARE = (240, 217, 181)
DARK_SQUARE = (181, 136, 99)
HIGHLIGHT_COLOR = (130, 151, 105)  # Subtle green for selected square

# Set up Display
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Python Chess Game")

# Initialize the Chess "Brains"
board = chess.Board()

# Dictionary to store images
IMAGES = {}

def load_images():
    """Loads all 12 piece images into memory and resizes them to fit squares."""
    pieces = ['wP', 'wR', 'wN', 'wB', 'wQ', 'wK', 'bP', 'bR', 'bN', 'bB', 'bQ', 'bK']
    for piece in pieces:
        img = pygame.image.load(f"images/{piece}.png")
        IMAGES[piece] = pygame.transform.scale(img, (SQUARE_SIZE, SQUARE_SIZE))

def draw_board():
    """Draws the background squares."""
    for row in range(ROWS):
        for col in range(COLS):
            color = LIGHT_SQUARE if (row + col) % 2 == 0 else DARK_SQUARE
            pygame.draw.rect(screen, color, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

def draw_highlight(selected_square):
    """Draws a thick green border over the selected piece."""
    if selected_square is not None:
        # Convert chess index back to screen row and column
        col = chess.square_file(selected_square)
        row = 7 - chess.square_rank(selected_square)
        
        # Draw a thick green border directly on top of the square
        pygame.draw.rect(screen, HIGHLIGHT_COLOR, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE), 5)            

def draw_pieces():
    """Reads the chess board state and draws the pieces."""
    for square in chess.SQUARES:
        piece = board.piece_at(square)
        if piece is not None:
            col = chess.square_file(square)
            row = 7 - chess.square_rank(square)
            
            color_prefix = 'w' if piece.color == chess.WHITE else 'b'
            piece_type = piece.symbol().upper()
            image_name = f"{color_prefix}{piece_type}"
            
            screen.blit(IMAGES[image_name], (col * SQUARE_SIZE, row * SQUARE_SIZE))

# Variables to keep track of user clicks
selected_square = None  # Stores the square index if a piece is clicked

# Load assets
load_images()

# Main Game Loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        elif event.type == pygame.MOUSEBUTTONDOWN:
            # Get the (x, y) coordinates of the mouse click
            mouse_pos = pygame.mouse.get_pos()
            
            # Convert screen coordinates to board columns and rows
            col = mouse_pos[0] // SQUARE_SIZE
            row = mouse_pos[1] // SQUARE_SIZE
            
            # Map row and col to python-chess square indexing
            clicked_square = chess.square(col, 7 - row)
            
            # First click: Player selects a piece
            if selected_square is None:
                piece = board.piece_at(clicked_square)
                # Ensure they clicked a piece belonging to the active player
                if piece is not None and piece.color == board.turn:
                    selected_square = clicked_square
            
            # Second click: Player chooses where to move the piece
            else:
                # Create a move object from the first click to the second click
                move = chess.Move(selected_square, clicked_square)
                
                # Check if it's a special pawn promotion move
                piece = board.piece_at(selected_square)
                if piece and piece.piece_type == chess.PAWN:
                    if chess.square_rank(clicked_square) in [0, 7]:
                        move.promotion = chess.QUEEN
                
                # If the move is legal, make it!
                if move in board.legal_moves:
                    board.push(move)
                    
                    if board.is_game_over():
                        print(f"Game over! Result: {board.result()}")
                
                # Reset the selection after the move attempt
                selected_square = None
                
    # Draw everything fresh each frame (Fix: removed selected_square from draw_board)
    draw_board()
    draw_pieces()
    draw_highlight(selected_square)
    pygame.display.flip()

pygame.quit()
sys.exit()