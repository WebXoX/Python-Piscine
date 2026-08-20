import numpy as np
from load_image import ft_load
import matplotlib.pyplot as plt


def ft_grayscale(image: list) -> list:
    """Here is function that grayscales the image"""
    weights = np.array([0.299, 0.587, 0.114])
    gray_image = image @ weights
    return gray_image


def ft_display(image: list) -> list:
    """Here is function the displays the image"""
    plt.imshow(image, cmap="gray")
    plt.axis('on')
    plt.show()


def ft_zoom(img_arr: list) -> list:
    """Here is function that zooms the image"""
    try:
        x = img_arr.shape[0]
        y = img_arr.shape[1]
        kx, ky = 400, 400
        ex = int((x - kx)//2)
        ey = int((y - ky)//2)
        print(f"ex: {ex}, ey: {ey}")
        zoomed = img_arr[ex:ex+kx, ey:ey+ky]
        print(f"New shape after slicing: {zoomed.shape}")
        print(zoomed)
        return zoomed
    except Exception as e:
        print(f"AssertionError: {e}")
    return 0


def main():
    """Here is a Main that tests the code"""
    # print(ft_display(ft_zoom(ft_load("./animal.jpeg"))))
    print(ft_display(ft_grayscale(ft_zoom(ft_load("./animal.jpeg")))))


if __name__ == "__main__":
    main()
