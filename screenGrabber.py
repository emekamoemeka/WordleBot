import mss
import os
import mss.tools
from PIL import Image
from collections import Counter




rowCoords = {
    0: 310,
    1: 380,
    2: 450,
    3: 520,
    4: 590,
    5: 660,
}

def grab_row(row):
    with mss.mss() as sct:
        monitor = sct.monitors[0]
        region = {
            "top": rowCoords[row],
            "left": 580,
            "width": 67,
            "height": 58
        }
        for i in range(5):
            screenshot = sct.grab(region)
            save_path = os.path.join("images/row" + str(row), "row" + str(row) + str(i) +  ".png")
            mss.tools.to_png(screenshot.rgb, screenshot.size, output=save_path)
            region["left"] += 67

def boardProcessing(oldBoard, seen):
    newBoard = ["", "", "", "", "", ""]
    for i in range((len(oldBoard))):
        for filename in sorted(os.listdir("images/row" + str(i))):
            color = get_dominant_color(os.path.join("images/row" + str(i), filename))
            if color == (65, 66, 66): #gray
                newBoard[i] += "_"
                seen.add(str(oldBoard[i][int(filename[4])]).lower())
            elif color == (100, 139, 83): #green
                newBoard[i] += str(oldBoard[i][int(filename[4])]).upper()
            elif color == (179, 157, 77): #yellow
                newBoard[i] += str(oldBoard[i][int(filename[4])]).lower()
    
    result = "\n".join(newBoard)
    print(result)
    return newBoard, seen 


def get_dominant_color(image_path):
    img = Image.open(image_path)
    img = img.convert('RGB')
    img = img.resize((50, 50))  # Resize for faster processing
    pixels = list(img.getdata())
    most_common = Counter(pixels).most_common(1)[0][0]
    return most_common

