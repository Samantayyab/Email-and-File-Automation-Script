import os
import shutil

# Make folders if not exist
if not os.path.exists("images"):
    os.mkdir("images")

# Move all .jpg files to 'images' folder
for file in os.listdir():
    if file.endswith(".jpg"):
        shutil.move(file, "images")

print("All JPG files moved to 'images' folder.")
