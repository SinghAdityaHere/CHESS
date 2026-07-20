import pygame
import sys

# Initialize Pygame
pygame.init()

# Game Constants
WIDTH, HEIGHT = 600, 600
ROWS, COLS = 8, 8
SQUARE_SIZE = WIDTH // COLS

# Colors (RGB format)
LIGHT_SQUARE = (240, 217, 181)  # Cream color
DARK_SQUARE = (181, 136, 99)    # Brown color

# Set up the window display
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Pygame Chess Board")

def draw_board():
    """Draws the alternating light and dark squares on the screen."""
    for row in range(ROWS):
        for col in range(COLS):
            # If row + col is even, it's a light square. If odd, it's dark.
            if (row + col) % 2 == 0:
                color = LIGHT_SQUARE
            else:
                color = DARK_SQUARE
                
            # Draw the square rectangle
            pygame.draw.rect(screen, color, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

# Main Game Loop
running = True
while running:
    # 1. Event Handling (Checks if you click the 'X' button to close the window)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    # 2. Draw everything
    draw_board()
    
    # 3. Refresh the screen display
    pygame.display.flip()

# Clean up and close the program
pygame.quit()
sys.exit()