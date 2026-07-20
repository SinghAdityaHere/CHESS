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

# Set up Display
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Pygame Chess Board")

# Initialize the Chess "Brains"
board = chess.Board()

# Dictionary to store our loaded images
IMAGES = {}

def load_images():
    """Loads all 12 piece images into memory and resizes them to fit squares."""
    pieces = ['wP', 'wR', 'wN', 'wB', 'wQ', 'wK', 'bP', 'bR', 'bN', 'bB', 'bQ', 'bK']
    for piece in pieces:
        # Load the image from the images folder
        img = pygame.image.load(f"images/{piece}.png")
        # Scale it perfectly to match our square size
        IMAGES[piece] = pygame.transform.scale(img, (SQUARE_SIZE, SQUARE_SIZE))

def draw_board():
    """Draws the background board squares."""
    for row in range(ROWS):
        for col in range(COLS):
            color = LIGHT_SQUARE if (row + col) % 2 == 0 else DARK_SQUARE
            pygame.draw.rect(screen, color, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

def draw_pieces():
    """Reads the chess board state and draws the pieces on the correct squares."""
    for square in chess.SQUARES:
        piece = board.piece_at(square)
        if piece is not None:
            # python-chess counts squares differently (0 is a1 at bottom-left)
            # We map its coordinate to Pygame's grid (0,0 is top-left)
            col = chess.square_file(square)
            row = 7 - chess.square_rank(square)
            
            # Determine the image name (e.g., 'wP' for white pawn)
            color_prefix = 'w' if piece.color == chess.WHITE else 'b'
            piece_type = piece.symbol().upper()
            image_name = f"{color_prefix}{piece_type}"
            
            # Draw the image onto the screen
            screen.blit(IMAGES[image_name], (col * SQUARE_SIZE, row * SQUARE_SIZE))

# Load images once before entering the loop
load_images()

# Main Game Loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    # 1. Clear and Draw Board Background
    draw_board()
    
    # 2. Layer the Pieces on top
    draw_pieces()
    
    # 3. Refresh Screen
    pygame.display.flip()

pygame.quit()
sys.exit()