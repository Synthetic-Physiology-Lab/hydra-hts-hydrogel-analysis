# -*- coding: utf-8 -*-
"""
Created on Wed May  8 17:13:41 2024

@author: Eloisa Torchia
"""

from PIL import Image, ImageDraw, ImageFont
import os
import re
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from PIL.Image import Resampling

# Configuration
folder_path = r'C:\Users\SPL_ImageAnalysis-WS\Desktop\prova\png'
output_image_path = r'C:\Users\SPL_ImageAnalysis-WS\Desktop\prova\Composite_Image.png'

# Well plate dimensions
# if you're mapping a 96 well plate:
#rows = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
#cols = range(1, 13)

# if you're mapping a 384 well plate:
rows = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P']
cols = range(1, 25)

# Image and font size assumptions
original_width, original_height = 4000, 4000
new_width, new_height = 800, 800
font_size = 300  # Adjust size as needed

# Loading a font
font = ImageFont.truetype("arial.ttf", font_size)

# Create a new blank image for the composite with extra space for labels
label_space = 300  # Space to accommodate labels
composite_image = Image.new('RGB', (new_width * len(cols) + label_space, new_height * len(rows) + label_space), "black")
draw = ImageDraw.Draw(composite_image)


# Function to load and resize images
def load_and_resize_image(filename):
    #well_id = re.search(r"Well([A-H][0-9]{2})", filename)
    well_id = re.search(r"Well([A-P][0-9]{2})", filename)

    if well_id:
        well_id = well_id.group(1)
        row = well_id[0]
        col = int(well_id[1:])
        if row in rows and col in range(1, 25):
            image_path = os.path.join(folder_path, filename)
            try:
                image = Image.open(image_path).resize((new_width, new_height), Resampling.LANCZOS)
                return image, row, col
            except IOError:
                print(f"Image {filename} not found. Using black placeholder.")
                return None, row, col
        else:
            return None, None, None
    else:
        print(f"No valid well identifier found in file {filename}")
        return None, None, None


# Load and place each image and draw labels
for filename in os.listdir(folder_path):
    if filename.endswith('.png'):
        result = load_and_resize_image(filename)
        if result:
            image, row, col = result
            if image:
                row_index = rows.index(row)
                col_index = col - 1
                x = label_space + new_width * col_index
                y = label_space + new_height * row_index
                composite_image.paste(image, (x, y))

# Adding row labels
for idx, row in enumerate(rows):
    draw.text((50, label_space + new_height * idx + new_height // 2 - font_size // 2), row, font=font, fill="white")

# Adding column labels
for idx, col in enumerate(cols):
    draw.text((label_space + new_width * idx + new_width // 2 - font_size // 2, 10), str(col), font=font, fill="white")

# Ensure the output directory exists
if not os.path.exists(os.path.dirname(output_image_path)):
    os.makedirs(os.path.dirname(output_image_path))

# Save the composite image
composite_image.save(output_image_path, 'PNG')
print(f'Composite image saved to {output_image_path}')

# Display the composite image
img = mpimg.imread(output_image_path)
plt.imshow(img)
plt.axis('off')
plt.show()
