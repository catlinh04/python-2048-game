from game.board import Board
from game import renderer
from game import move
import time, sys, os, msvcrt
def clear_screen():
    if os.name == 'nt':
        os.system('cls')
    else:
        print('\033[2J\033[H', end='')

def main():
    b = Board()
    b.start()
    try:
        FPS = 30
        dt = 1.0 / FPS
        while True:
            clear_screen()
            renderer.display(b.grid)
            sys.stdout.flush()
            if not b.has_move():
                print("Game Over")
                break
            if msvcrt.kbhit():
                k = msvcrt.getwch().lower()
                if k == 'q':
                    break
                elif k == 'd':
                    move.merge_right(b.grid); b.random_cell()
                elif k == 'a':
                    move.merge_left(b.grid); b.random_cell()
                elif k == 'w':
                    move.merge_top(b.grid); b.random_cell()
                elif k == 's':
                    move.merge_bottom(b.grid); b.random_cell()

            time.sleep(dt)
    except KeyboardInterrupt:
        print("Exit")

main()