import sys as sys

def console(arr: int, lens: int) -> int:
    """This function prints the result in the expected format."""
    print(f"The text contains {lens} characters:")
    print(f"{arr[0]} upper letters")
    print(f"{arr[1]} lower letters")
    print(f"{arr[2]} punctuation marks")
    print(f"{arr[3]} spaces")
    print(f"{arr[4]} digits")


def excutes(input_str: str) -> str:
    """This function retunrs string metrix in terms of character types """
    arr = [0, 0, 0, 0, 0]
    for i in input_str:
        if i.isupper():
            arr[0] += 1
        elif i.islower():
            arr[1] += 1
        elif i in '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~':
            arr[2] += 1
        elif i.isspace():
            arr[3] += 1
        elif i.isnumeric():
            arr[4] += 1
    return console(arr, len(input_str))


def main():
    """This is the main function that validates the input and calls the
    helper functions."""
    try:
        # Read the input string from the user
        if len(sys.argv) != 2:
            raise AssertionError("more than one argument is provided")
        # Check if the input string is empty
        try:
            input_str = str(sys.argv[1])
            if input_str is None or len(input_str) == 0:
                raise AssertionError("Please Provide valid string")
        except ValueError:
            raise AssertionError("argument is not an integer")
        excutes(input_str)
    except Exception as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
