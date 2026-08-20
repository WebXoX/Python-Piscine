import numpy as np
from load_image import ft_load
import matplotlib.pyplot as plt


def ft_invert(array) -> list:
    """Here is function that inverts the image"""
    flipped = 255 - array
    return flipped


def ft_red(array) -> list:
    """Here is function that changes the image red"""
    red = array * [1, 0, 0]
    return red


def ft_green(array) -> list:
    """Here is function that changes the image green"""
    green = np.zeros((array.shape[0], array.shape[1], 3), dtype=array.dtype)
    for x in range(array.shape[0]):
        for y in range(array.shape[1]):
            green[x][y] = [0, array[x][y][1], 0]
    return green


def ft_blue(array) -> list:
    """Here is function that changes the image blue"""
    blue = np.zeros((array.shape[0], array.shape[1], 3), dtype=array.dtype)
    for x in range(array.shape[0]):
        for y in range(array.shape[1]):
            blue[x][y] = [0, 0, array[x][y][2]]
    return blue


def ft_grey(array) -> list:
    """Here is function that changes the image grey"""
    grey = np.zeros_like(array)
    for x in range(array.shape[0]):
        for y in range(array.shape[1]):
            grey[x][y] = np.mean([array[x][y][0],
                                 array[x][y][1], array[x][y][2]])
    return grey


def ft_display(image: list) -> list:
    """Here is function that displays the image"""
    plt.imshow(image)
    plt.axis('on')
    plt.show()


def ft_rotate(image: list) -> list:
    """Rotate an image by 90 degrees counter-clockwise."""
    try:
        if image is None or len(image.shape) < 2:
            raise ValueError("Image must be a 2D or 3D array")
        height, width, channels = image.shape
        theta = np.radians(90)
        cx = width / 2
        cy = height / 2
        new_image = np.zeros_like(image)

        for y in range(height):
            for x in range(width):

                # Move origin to center
                x_centered = x - cx
                y_centered = y - cy

                # Rotate
                x_rotated = (
                    np.cos(theta) * x_centered
                    - np.sin(theta) * y_centered
                )

                y_rotated = (
                    np.sin(theta) * x_centered
                    + np.cos(theta) * y_centered
                )

                # Move origin back
                x_new = round(x_rotated + cx)
                y_new = round(y_rotated + cy)

                # Make sure we're inside the image
                if 0 <= x_new < width and 0 <= y_new < height:
                    new_image[y_new][x_new] = image[y][x]
        print(f"New shape after Transpose: {new_image.shape}")
        print(new_image)
        return new_image
    except Exception as e:
        print(f"AssertionError: {e}")
    return 0


def ft_zoom(img_arr: list) -> list:
    """Here is function that zooms the image"""
    try:
        x = img_arr.shape[0]
        y = img_arr.shape[1]
        kx, ky = 400, 400
        ex = int((x - kx)//2)
        ey = int((y - ky)//2)
        zoomed = img_arr[ex:ex+kx, ey:ey+ky]
        print(f"The shape of zoomed image is: {zoomed.shape}")
        print(zoomed)
        return zoomed
    except Exception as e:
        print(f"AssertionError: {e}")
    return 0


def main():
    """Here is a Main that tests the code"""
    array = ft_load("landscape.jpg")
    ft_display(array)
    ft_display(ft_invert(array))
    ft_display(ft_red(array))
    ft_display(ft_green(array))
    ft_display(ft_blue(array))
    ft_display(ft_grey(array))
    print(ft_invert.__doc__)


if __name__ == "__main__":
    main()
