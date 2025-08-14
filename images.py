import os
from PIL import Image

# Configuration
input_folder = "input_images"
output_folder = "output_images"
new_size = (800, 600)  # Width, Height
output_format = "JPEG"  # You can use "PNG", "JPEG", etc.

# Ensure output folder exists
os.makedirs(output_folder, exist_ok=True)

# Process each image
for filename in os.listdir(input_folder):
    if filename.lower().endswith((".png", ".jpg", ".jpeg", ".bmp", ".gif", ".tiff")):
        img_path = os.path.join(input_folder, filename)
        with Image.open(img_path) as img:
            img_resized = img.resize(new_size)
            base_name = os.path.splitext(filename)[0]
            output_path = os.path.join(output_folder, f"{base_name}.{output_format.lower()}")
            img_resized.save(output_path, output_format)
            print(f"Processed: {filename} → {output_path}")

print("Batch resizing completed!")
