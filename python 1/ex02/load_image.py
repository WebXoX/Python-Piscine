import numpy as np
from PIL import Image


def ft_load(path: str) -> list:
    """Here is function that loads the image and returns the pixel data as a numpy array."""
    try:
        img = Image.open(path)

        pixels = np.array(img)
        print(f"The shape of image is: {pixels.shape}")
        print(pixels)
        return pixels
    except Exception as e:
        print(f"AssertionError: {e}")
    return 0


def main():
    """Here is a Main that tests the code"""
    print(ft_load("./landscape.jpg"))
    print(ft_load("./animal.jpeg"))


if __name__ == "__main__":
    main()
