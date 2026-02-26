import cv2
import numpy as np
from PIL import Image


def load_image(image_path):
    """Load an image from the given file path.

    Args:
        image_path: Path to the image file.

    Returns:
        The loaded image as a NumPy array, or None if loading fails.
    """
    image = cv2.imread(image_path)
    if image is None:
        print(f"Error: Unable to load image from '{image_path}'.")
        return None
    return image


def main():
    """Main entry point for the application."""
    print("Computer Vision Project - Ready")


if __name__ == "__main__":
    main()
