import sys as sys

def main():
    try:
        # Read the input string from the user
        if len(sys.sys.argv) != 2:
            raise AssertionError("more than one argument is provided")
        # Check if the input string is empty
        try:
                input_int = int(sys.sys.argv[1])
        except ValueError:
                raise AssertionError("argument is not an integer")
        
        if input_int % 2 == 0:
            print("I'm Even")
        elif input_int%2 == 1:
            print("I'm Odd")
    except Exception as e:
        print(f"AssertionError: {e}")

if __name__== "__main__":
    main()