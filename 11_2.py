from PIL import Image
import os

files = os.listdir("images")

for file in files:
    if file[-4:] == ".jpg" or file[-4:] == ".png":
        img = Image.open("images/" + file)
        img.show()