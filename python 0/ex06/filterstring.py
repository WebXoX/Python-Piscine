import sys as sys
import ft_filter as ft_filter

def filterstring():
    try:
        # Read the input string from the user
        if len(sys.argv) != 3:
            raise AssertionError("the arguments are bad")
        S = sys.argv[1]
        N = int(sys.argv[2])

        words = S.split()
        result = ft_filter.ft_filter(lambda x: len(x) > N,
            [word for word in words]
        )

        print(list(result))
    except Exception as e:
        print(f"AssertionError: {e}")

filterstring()