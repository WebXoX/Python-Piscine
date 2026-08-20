import numpy as np
from load_image import ft_load 
import matplotlib.pyplot as plt

def ft_grayscale(image: list) -> list:
    weights = np.array([0.299, 0.587, 0.114])
    gray_image = image @ weights
    return gray_image
  

def ft_display(image: list) -> list:
    plt.imshow(image, cmap="gray")
    plt.show()

def ft_rotate(image: list) -> list:
    """Rotate an image by 90 degrees counter-clockwise."""
    try:
        if image is None or len(image.shape) < 2:
            raise ValueError("Image must be a 2D or 3D array")
        rotate_matrix = np.array([[0, 1,0], [-1, 0,0], [0,0,1]])
        print(f"The shape of image is: {image.shape}")
        print(f"The shape of rotate_matrix is: {rotate_matrix.shape}")
        rotated =  rotate_matrix @  image
        print(f"The shape of rotated image is: {rotated.shape}")
        return rotated
    except Exception as e:
        print(f"AssertionError: {e}")
    return 0


def ft_zoom(img_arr: list) -> list:
    """Here is function the slices an array"""
    try:
        x = img_arr.shape[0]
        y = img_arr.shape[1]
        print(f"The shape of image is: {img_arr.shape}")
        kx, ky = 400, 400
        ex = int((x - kx)//2)
        ey = int((y - ky)//2)
        print(f"ex: {ex}, ey: {ey}")
        zoomed = img_arr[ex:ex+kx, ey:ey+ky]
        print(f"The shape of zoomed image is: {zoomed.shape}")
        return zoomed
    except Exception as e:
        print(f"AssertionError: {e}")
    return 0


def main():
    """Here is a Main that tests the code"""
    print(ft_display(ft_zoom(ft_load("./animal.jpeg"))))
    print(ft_display((ft_rotate(ft_zoom(ft_load("./animal.jpeg"))))))


if __name__ == "__main__":
    main()
