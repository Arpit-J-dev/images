# images
# Image Resizer Tool

## Objective
A Python script to batch resize and convert images in a folder using the Pillow library.

## Tools Used
- Python
- Pillow (PIL)
- OS module

## How It Works
1. Reads all images from the `input_images` folder.
2. Resizes them to a fixed width and height.
3. Saves the resized images in the `output_images` folder in the desired format (e.g., JPEG, PNG).

## Setup & Usage
1. Install Pillow if not already installed:
   pip install pillow

2. Place the images you want to resize in a folder named `input_images`.

3. Modify the script variables:
   - `new_size` → Set the desired width and height.
   - `output_format` → Choose the desired image format (JPEG, PNG, etc.).

4. Run the script:
   python image_resizer.py

5. The resized images will be saved in the `output_images` folder.

## Notes
- Supported formats: PNG, JPG, JPEG, BMP, GIF, TIFF.
- The script automatically creates the `output_images` folder if it doesn’t exist.
- Original images remain unchanged.

## Outcome
Automates image resizing and format conversion for an entire folder of images.
