from screenGrabber import grab_row
from logic import decide_next_guess, reset 
import pyautogui
import time
from screenGrabber import get_dominant_color




def type_word(word):
    pyautogui.write(word, interval=0)
    pyautogui.press('enter')


def main():
    board = []
    seen = set()
    time.sleep(5)
    gameCount = 0

    while gameCount < 10:
        gameCount += 1
        reset()
        board = []
        seen = set()

        for i in range(6):
            guess = decide_next_guess(board, seen) 
            if guess == "SOLVED":
                break
            type_word(guess)
            board.append(guess)
            time.sleep(0.15)


if __name__ == "__main__":
    main()




        

            
