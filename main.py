import pygame
import sys
import chess

# Initialize Pygame
pygame.init()
pygame.font.init()  # Initialize font subsystem

# Game Constants
BOARD_WIDTH, HEIGHT = 600, 600
SIDEBAR_WIDTH = 250  # Space for the move log
WIDTH = BOARD_WIDTH + SIDEBAR_WIDTH  # Total window width
ROWS, COLS = 8, 8
SQUARE_SIZE = BOARD_WIDTH // COLS

# Colors
LIGHT_SQUARE = (240, 217, 181)
DARK_SQUARE = (181, 136, 99)
HIGHLIGHT_COLOR = (130, 151, 105)
SIDEBAR_COLOR = (50, 50, 50)       # Dark charcoal sidebar
TEXT_COLOR = (240, 240, 240)        # Off-white text

# Set up Display (Wider to fit the sidebar)
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Python Chess Game with Move History")

# Set up Font
FONT = pygame.font.SysFont("Arial", 18)

# Initialize the Chess "Brains"
board = chess.Board()
IMAGES = {}

def load_images():
    pieces = ['wP', 'wR', 'wN', 'wB', 'wQ', 'wK', 'bP', 'bR', 'bN', 'bB', 'bQ', 'bK']
    for piece in pieces:
        img = pygame.image.load(f"images/{piece}.png")
        IMAGES[piece] = pygame.transform.scale(img, (SQUARE_SIZE, SQUARE_SIZE))

def draw_board():
    for row in range(ROWS):
        for col in range(COLS):
            color = LIGHT_SQUARE if (row + col) % 2 == 0 else DARK_SQUARE
            pygame.draw.rect(screen, color, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

def draw_highlight(selected_square):
    if selected_square is not None:
        col = chess.square_file(selected_square)
        row = 7 - chess.square_rank(selected_square)
        pygame.draw.rect(screen, HIGHLIGHT_COLOR, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE), 5)            

def draw_pieces():
    for square in chess.SQUARES:
        piece = board.piece_at(square)
        if piece is not None:
            col = chess.square_file(square)
            row = 7 - chess.square_rank(square)
            color_prefix = 'w' if piece.color == chess.WHITE else 'b'
            piece_type = piece.symbol().upper()
            image_name = f"{color_prefix}{piece_type}"
            screen.blit(IMAGES[image_name], (col * SQUARE_SIZE, row * SQUARE_SIZE))

def draw_sidebar():
    """Draws the sidebar background and lists the move log."""
    # 1. Draw Sidebar Background
    pygame.draw.rect(screen, SIDEBAR_COLOR, (BOARD_WIDTH, 0, SIDEBAR_WIDTH, HEIGHT))
    
    # 2. Title Text
    title_surface = FONT.render("Move History", True, TEXT_COLOR)
    screen.blit(title_surface, (BOARD_WIDTH + 20, 20))
    
    # 3. Generate Move List Text pairs (e.g., 1. e4 e5)
    moves = board.move_stack
    temp_board = chess.Board()  # Temporary board to format moves into standard notation
    move_strings = []
    
    for i in range(0, len(moves), 2):
        move_num = (i // 2) + 1
        
        # Format White's move
        white_move_san = temp_board.san(moves[i])
        temp_board.push(moves[i])
        
        # Format Black's move if it exists
        black_move_san = ""
        if i + 1 < len(moves):
            black_move_san = temp_board.san(moves[i+1])
            temp_board.push(moves[i+1])
            
        move_strings.append(f"{move_num}. {white_move_san} {black_move_san}")
    
    # 4. Render the list items onto the sidebar (limit to recent 20 lines to avoid screen clipping)
    y_offset = 60
    for move_str in move_strings[-22:]:  
        text_surface = FONT.render(move_str, True, TEXT_COLOR)
        screen.blit(text_surface, (BOARD_WIDTH + 20, y_offset))
        y_offset += 24

# Variables to keep track of user clicks
selected_square = None
load_images()

# Main Game Loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            
            # Restrict click detection to just the board area
            if mouse_pos[0] < BOARD_WIDTH:
                col = mouse_pos[0] // SQUARE_SIZE
                row = mouse_pos[1] // SQUARE_SIZE
                clicked_square = chess.square(col, 7 - row)
                
                if selected_square is None:
                    piece = board.piece_at(clicked_square)
                    if piece is not None and piece.color == board.turn:
                        selected_square = clicked_square
                else:
                    move = chess.Move(selected_square, clicked_square)
                    piece = board.piece_at(selected_square)
                    if piece and piece.piece_type == chess.PAWN:
                        if chess.square_rank(clicked_square) in [0, 7]:
                            move.promotion = chess.QUEEN
                    
                    if move in board.legal_moves:
                        board.push(move)
                        if board.is_game_over():
                            print(f"Game over! Result: {board.result()}")
                    
                    selected_square = None
                
    # Drawing Pipeline
    draw_board()
    draw_pieces()
    draw_highlight(selected_square)
    draw_sidebar()  # Draw the new sidebar layer
    
    pygame.display.flip()

pygame.quit()
sys.exit()