# Import necessary libraries
import os
from PIL import Image

# --- Configuration ---
# 1. Define the input and output folders
input_folder = 'input_images'
output_folder = 'output_images'

# 2. Define the desired width and height for the resized images
new_width = 800
new_height = 600
# ---------------------

# Create the output folder if it doesn't already exist
if not os.path.exists(output_folder):
    os.makedirs(output_folder)
    print(f"Created output folder: {output_folder}")

print(f"Starting batch resize to {new_width}x{new_height} pixels...")

# Loop through all files in the input folder
for filename in os.listdir(input_folder):
    # Construct the full file path for input image
    input_path = os.path.join(input_folder, filename)
    
    # Check if it's a file before processing
    if os.path.isfile(input_path):
        try:
            # Open the image using a 'with' block for safety
            with Image.open(input_path) as img:
                # Resize the image using the specified dimensions
                resized_img = img.resize((new_width, new_height))
                
                # Construct the full file path for the output image
                output_path = os.path.join(output_folder, filename)
                
                # Save the resized image to the output folder
                resized_img.save(output_path)
                
                print(f"✅ Successfully resized {filename}")

        except Exception as e:
            # Handle cases where the file might not be a valid image
            print(f"❌ Could not resize {filename}. Reason: {e}")

print("\nBatch processing complete! 🎉")