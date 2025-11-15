# connect_four.py
import pygame
import sys
import math

# Pygame init
pygame.init()

# Game constants
ROW_COUNT = 6
COL_COUNT = 7
SQUARESIZE = 100
RADIUS = int(SQUARESIZE/2 - 8)
WIDTH = COL_COUNT * SQUARESIZE
HEIGHT = (ROW_COUNT + 1) * SQUARESIZE  # extra row on top for piece preview
SIZE = (WIDTH, HEIGHT)

# Colors (RGB)
BLACK  = (0, 0, 0)
BLUE   = (28, 80, 170)
WHITE  = (255, 255, 255)
RED    = (220, 50, 50)
YELLOW = (240, 200, 30)

screen = pygame.display.set_mode(SIZE)
pygame.display.set_caption("Connect Four(2 Players)")

font = pygame.font.SysFont("monospace", 48)

def create_board():
    return [[0 for _ in range(COL_COUNT)] for _ in range(ROW_COUNT)]

def drop_piece(board, row, col, piece):
    board[row][col] = piece

def is_valid_location(board, col):
    return board[0][col] == 0

def get_next_open_row(board, col):
    for r in range(ROW_COUNT-1, -1, -1):
        if board[r][col] == 0:
            return r
    return None

def winning_move(board, piece):
    # Horizontal
    for r in range(ROW_COUNT):
        for c in range(COL_COUNT - 3):
            if all(board[r][c+i] == piece for i in range(4)):
                return True
    # Vertical
    for c in range(COL_COUNT):
        for r in range(ROW_COUNT - 3):
            if all(board[r+i][c] == piece for i in range(4)):
                return True
    # Pos diagonal
    for r in range(ROW_COUNT - 3):
        for c in range(COL_COUNT - 3):
            if all(board[r+i][c+i] == piece for i in range(4)):
                return True
    # Neg diagonal
    for r in range(3, ROW_COUNT):
        for c in range(COL_COUNT - 3):
            if all(board[r-i][c+i] == piece for i in range(4)):
                return True
    return False

def draw_board(board):
    # Draw background
    for c in range(COL_COUNT):
        for r in range(ROW_COUNT):
            pygame.draw.rect(screen, BLUE, (c*SQUARESIZE, (r+1)*SQUARESIZE, SQUARESIZE, SQUARESIZE))
            pygame.draw.circle(screen, BLACK, (int(c*SQUARESIZE + SQUARESIZE/2), int((r+1)*SQUARESIZE + SQUARESIZE/2)), RADIUS)
    # Draw pieces
    for c in range(COL_COUNT):
        for r in range(ROW_COUNT):
            if board[r][c] == 1:
                pygame.draw.circle(screen, RED, (int(c*SQUARESIZE + SQUARESIZE/2), int((r+1)*SQUARESIZE + SQUARESIZE/2)), RADIUS)
            elif board[r][c] == 2:
                pygame.draw.circle(screen, YELLOW, (int(c*SQUARESIZE + SQUARESIZE/2), int((r+1)*SQUARESIZE + SQUARESIZE/2)), RADIUS)
    pygame.display.update()

def is_board_full(board):
    return all(board[0][c] != 0 for c in range(COL_COUNT))

def main():
    board = create_board()
    game_over = False
    turn = 0  # 0 -> Player 1 (RED), 1 -> Player 2 (YELLOW)

    draw_board(board)
    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if game_over:
                # Press R to restart
                if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    board = create_board()
                    game_over = False
                    turn = 0
                    screen.fill(BLACK)
                    draw_board(board)
                continue

            # mouse motion - draw preview at top
            if event.type == pygame.MOUSEMOTION:
                pygame.draw.rect(screen, BLACK, (0, 0, WIDTH, SQUARESIZE))
                x_pos = event.pos[0]
                if turn == 0:
                    pygame.draw.circle(screen, RED, (x_pos, int(SQUARESIZE/2)), RADIUS)
                else:
                    pygame.draw.circle(screen, YELLOW, (x_pos, int(SQUARESIZE/2)), RADIUS)
                pygame.display.update()

            # mouse click - place piece
            if event.type == pygame.MOUSEBUTTONDOWN:
                pygame.draw.rect(screen, BLACK, (0, 0, WIDTH, SQUARESIZE))
                x_pos = event.pos[0]
                col = x_pos // SQUARESIZE

                if col < 0 or col >= COL_COUNT:
                    # click outside board horizontally
                    continue

                if is_valid_location(board, col):
                    row = get_next_open_row(board, col)
                    if row is None:
                        continue
                    piece = 1 if turn == 0 else 2
                    drop_piece(board, row, col, piece)

                    draw_board(board)

                    if winning_move(board, piece):
                        label = font.render(f"Player {piece} wins!", True, RED if piece == 1 else YELLOW)
                        screen.blit(label, (40, 10))
                        pygame.display.update()
                        game_over = True
                        # show instructions to restart
                        small = pygame.font.SysFont("monospace", 24)
                        instr = small.render("Press 'R' to play again or close window to exit.", True, WHITE)
                        screen.blit(instr, (10, HEIGHT - 30))
                        pygame.display.update()
                    elif is_board_full(board):
                        label = font.render("Draw!", True, WHITE)
                        screen.blit(label, (WIDTH//3 - 20, 10))
                        pygame.display.update()
                        game_over = True
                        small = pygame.font.SysFont("monospace", 24)
                        instr = small.render("Press 'R' to play again or close window to exit.", True, WHITE)
                        screen.blit(instr, (10, HEIGHT - 30))
                        pygame.display.update()
                    else:
                        turn = (turn + 1) % 2

        # small delay to reduce CPU usage
        pygame.time.wait(10)

if __name__ == "__main__":
    main()
