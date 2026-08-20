

def give_bmi(height: list[int | float],
             weight: list[int | float]) -> list[int | float]:
    """Here is a function that calculates bmi, supports multiple entries"""
    if (len(height) != len(weight)):
        raise ("Lists are not of the same size!")
    if not all(isinstance(item, (int, float)) for item in height):
        raise Exception("height contains invalid types")
    if not all(isinstance(item, (int, float)) for item in weight):
        raise Exception("weight contains invalid types")
    return [weight[x] / (height[x] * height[x]) for x in range(len(height))]


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """Boolean function to check if bmi is target is achieved"""
    return [x > limit for x in bmi]


def main():
    """ """
    print(give_bmi([1.1, 2.1], [1, 1]))


if __name__ == "__main__":
    main()
