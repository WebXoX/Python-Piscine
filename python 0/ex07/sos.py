import sys as sys

NESTED_MORSE ={
    ' ': '/ ','A': '.-','B': '-...','C': '-.-.',
    'D': '-..','E': '.','F': '..-.','G': '--.',
    'H': '....','I': '..','J': '.---','K': '-.-',
    'L': '.-..','M': '--','N': '-.','O': '---',
    'P': '.--.','Q': '--.-','R': '.-.','S': '...',
    'T': '-','U': '..-','V': '...-','W': '.--',
    'X': '-..-','Y':'-.--','Z': '--..','0': '-----',
    '1': '.----','2': '..---','3': '...--','4': '....-',
    '5': '.....','6': '-....','7': '--...','8': '---..','9': '----.'
    }

def main():
    try:
        if len(sys.argv) != 2:
            raise AssertionError("the arguments are bad")
        input_str = str(sys.argv[1])
        if input_str is None or len(input_str) == 0:
            raise AssertionError("Please Provide valid string")
        result = [NESTED_MORSE[i.upper()] for i in input_str]
        print(' '.join(result))
    except Exception as e:
        print(f"AssertionError: the arguments are bad")

if __name__ == "__main__":
    main()