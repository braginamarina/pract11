from PIL import Image, ImageFilter
import os

os.mkdir("result")
files = os.listdir("images")

for file in files:
    img = Image.open("images/" + file)
    img = img.filter(ImageFilter.EMBOSS)
    img.save("result/" + file)