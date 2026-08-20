import numpy as np
from load_image import ft_load
import matplotlib.pyplot as plt


def ft_grayscale(image: list) -> list:
    """Here is function that grayscales the image"""
    weights = np.array([0.299, 0.587, 0.114])
    gray_image = image @ weights
    print(f"New shape after grayscale: {gray_image.shape}")
    print(gray_image)

    return gray_image


def ft_display(image: list) -> None:
    """Here is function that displays the image"""
    try:
        plt.imshow(image, cmap="gray")
        plt.axis('on')
        plt.show()
    except Exception as e:
        print(f"AssertionError: {e}")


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
    (ft_display(ft_grayscale((ft_rotate(ft_zoom(ft_load("./animal.jpeg")))))))


if __name__ == "__main__":
    main()
