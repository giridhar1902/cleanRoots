from PIL import Image
import os
import shutil

# Backup the original image
original_path = "Clean Roots LOGO.png"
backup_path = "Clean Roots LOGO_original.png"

if not os.path.exists(backup_path):
    shutil.copy(original_path, backup_path)

try:
    with Image.open(backup_path) as img:
        img = img.convert("RGBA")
        # Getbbox gets the bounding box of non-zero alpha
        bbox = img.getbbox()
        if bbox:
            cropped = img.crop(bbox)
            cropped.save(original_path)
            print(f"Cropped successfully! Bounding box: {bbox}")
        else:
            print("No non-transparent pixels found!")
except Exception as e:
    print(f"Error: {e}")
