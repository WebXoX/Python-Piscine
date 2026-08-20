import numpy as np


def slice_me(family: list, start: int, end: int) -> list:
    """Here is function the slices an array"""
    if not isinstance(family, list):
        raise TypeError("The type is not a list")

    if not all(isinstance(x, list) for x in family):
        raise TypeError("This is a contaminated list")

    row_size = len(family[0])
    if not all(len(row) == row_size for row in family):
        raise AssertionError("Lists are not the same size")

    print(f"My shape is : {np.shape(family)}")
    print(f"My new shape is : {np.shape(family[start:end])}")
    return family[start:end]


def main():
    """Here is a Main that tests the code"""
    family = [[1.80, 78.4],
              [2.15, 102.7],
              [2.10, 98.5],
              [1.88, 75.2]]

    print(slice_me(family, 0, 2))
    print(slice_me(family, 1, -2))


if __name__ == "__main__":
    main()
