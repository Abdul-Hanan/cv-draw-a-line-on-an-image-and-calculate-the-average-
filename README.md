# Computer Vision Project: Line RGB Average

This project demonstrates how to draw a line on an image and calculate the average RGB pixel value along that line using OpenCV and NumPy. It is specifically designed to run on headless servers (without a graphical user interface), saving all visual output to files.

## Features

-   Generates a synthetic test image with distinct color regions (red, green, blue).
-   Draws a predefined line on the image.
-   Calculates the average BGR (and converted RGB) values of all pixels that lie along the drawn line.
-   Saves the image with the drawn line to an output file (`output_line_drawn.png`).
-   Prints the calculated average RGB/BGR values to the console.
-   Runs non-interactively without any display windows.

## Requirements

The project uses the following Python libraries:

-   `opencv-python-headless`: OpenCV library without GUI dependencies, suitable for server environments.
-   `numpy`: For numerical operations, especially with image data.

A `requirements.txt` file is provided for easy installation.

## How to Run

1.  **Save the files:**
    -   Save the Python code as `main.py`.
    -   Save the `requirements.txt` content as `requirements.txt`.
    -   Save this `README.md` content as `README.md`.

2.  **Install dependencies:**
    Open your terminal or command prompt in the directory where you saved the files and run:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the script:**
    Execute the Python script from your terminal:
    ```bash
    python main.py
    ```

## Output

Upon successful execution, the script will:

-   Print detailed progress and results to the console, including the average BGR and RGB values along the line.
-   Generate an image file named `output_line_drawn.png` in the same directory, showing the synthetic image with the calculated line drawn in white. This file demonstrates visually which pixels were considered for the average calculation.