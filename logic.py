from screenGrabber import grab_row, boardProcessing
from words import word_list
import pyautogui
import time

def reset():
    time.sleep(0.75)
    pyautogui.click(x=971, y=239)
    pyautogui.click(x=545, y=694)

def decide_next_guess(board, seen):
    global available_words
    available_words = set(word_list)

    if not board:
        return "HAVEN"

    elif len(board) == 1:
        return "JUMPY"
    elif len(board) == 2:
        return "FRITZ"
    elif len(board) == 3:
        return "CLOGS"
    elif len(board) == 4:
        grab_row(0)
        grab_row(1)
        grab_row(2)
        grab_row(3)
        newBoard, seen = boardProcessing(board, seen)
        yellows = set()
        for row in newBoard:
            for char in row:
                if char.islower():
                    yellows.add(char)

        green = {}
        for word in newBoard:
            for i in range(len(word)):
                if word[i].isupper():
                    green[i] = word[i].lower()
        print(green)
        #for every word available
        for word in word_list: 
            #removes words containing grays
            if any(c in word for c in seen):
                available_words.discard(word)
            
            #remove words not containing yellows
            if any(c not in word for c in yellows):    
                available_words.discard(word)

            #remove words not matching greens
            for key in green:
                if word[key] != green[key]:
                    available_words.discard(word)   


        guess = available_words.pop()
        return guess.upper()
    else:
        row = grab_row(4)
        count = 0
        newBoard, seen = boardProcessing(board, seen)
        
        if newBoard[4].isupper():
            print("Solved")
            available_words = set(word_list)
            return "SOLVED"

        yellows = set()
        for row in newBoard:
            for char in row:
                if char.islower():
                    yellows.add(char)
        green = {}
        for word in newBoard:
            for i in range(len(word)):
                if word[i].isupper():
                    green[i] = word[i].lower()
        print(green)
        #for every word available
        for word in word_list: 
            #removes words containing grays
            if any(c in word for c in seen):
                available_words.discard(word)
            
            #remove words not containing yellows
            if any(c not in word for c in yellows):    
                available_words.discard(word)

            #remove words not matching greens
            for key in green:
                if word[key] != green[key]:
                    available_words.discard(word)  

        
        guess = available_words.pop()
        return guess.upper()
        






    