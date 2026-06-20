import cv2
import numpy as np
import os

def create_synthetic_image(height=200, width=300):
    """
    Creates a synthetic image with distinct color regions for testing.
    - Left third: Red (BGR: 0, 0, 255)
    - Middle third: Green (BGR: 0, 255, 0)
    - Right third: Blue (BGR: 255, 0, 0)
    """
    img = np.zeros((height, width, 3), dtype=np.uint8)

    # Red region (0 to 1/3 width)
    img[:, :width // 3] = [0, 0, 255]
    # Green region (1/3 to 2/3 width)
    img[:, width // 3:2 * width // 3] = [0, 255, 0]
    # Blue region (2/3 to full width)
    img[:, 2 * width // 3:] = [255, 0, 0]

    print(f"  - Generated synthetic image of size {width}x{height} pixels.")
    return img

def main():
    print("--- Starting Computer Vision Project ---")
    print("Objective: Draw a line on an image and calculate the average RGB value along that line.")
    print("Running in headless mode, all visual output saved to files.")

    # Define image parameters and line coordinates
    image_height, image_width = 200, 300
    
    # Line points (x, y)
    # This line is chosen to cross all three color regions (red, green, blue)
    pt1 = (50, 50)  # Starting point in the red region
    pt2 = (250, 150) # Ending point in the blue region, crossing green
    
    line_color_display = (255, 255, 255) # White color for drawing the line on the output image (BGR)
    line_thickness = 2                   # Thickness of the line in pixels

    # 1. Create a synthetic test image
    print("\n[Step 1/3] Generating synthetic image...")
    original_image = create_synthetic_image(image_height, image_width)
    
    # 2. Draw the line on a copy of the image and save it
    print("\n[Step 2/3] Drawing line and saving visual output...")
    image_with_line = original_image.copy()
    cv2.line(image_with_line, pt1, pt2, line_color_display, line_thickness)
    
    output_image_filename = "output_line_drawn.png"
    cv2.imwrite(output_image_filename, image_with_line)
    print(f"  - Line drawn on image from {pt1} to {pt2}.")
    print(f"  - Visual output saved to '{output_image_filename}'.")

    # 3. Calculate the average RGB value along the line
    print("\n[Step 3/3] Calculating average RGB along the line...")
    
    # Create a blank mask to identify the pixels covered by the line
    # The mask will be a single channel (grayscale) image.
    line_mask = np.zeros((image_height, image_width), dtype=np.uint8)
    
    # Draw the line onto the mask using a white color (255) to mark its pixels
    cv2.line(line_mask, pt1, pt2, 255, line_thickness) 
    
    # Get the (row, column) coordinates of all pixels where the mask is white (i.e., on the line)
    # np.where returns a tuple of arrays: (y_coordinates, x_coordinates)
    line_y_coords, line_x_coords = np.where(line_mask == 255)

    if line_y_coords.size == 0:
        print("  - Error: No pixels found along the specified line. Ensure line coordinates are valid and within image bounds.")
        print("--- Project Aborted ---")
        return

    # Extract the BGR pixel values from the original image at the identified line coordinates
    # original_image[y_coords, x_coords] efficiently selects all pixels
    pixels_on_line = original_image[line_y_coords, line_x_coords]

    # Calculate the average BGR values for these pixels
    # axis=0 means average across the pixels, resulting in one average B, one average G, one average R
    average_bgr = np.mean(pixels_on_line, axis=0)

    # OpenCV uses BGR format, convert to RGB for more intuitive display
    average_rgb = average_bgr[::-1] # Reverse the array: [B, G, R] -> [R, G, B]

    print(f"  - Number of pixels sampled along the line: {pixels_on_line.shape[0]}")
    print(f"  - Average BGR values along the line: {average_bgr}")
    print(f"  - Average RGB values along the line: {average_rgb}")

    print("\n--- Project Completed Successfully ---")

if __name__ == "__main__":
    main()