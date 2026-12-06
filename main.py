# ---------------------------------------------------------
# Main file that ties everything together and communicates with the user.
# Author : Mathis Hernandez, 295585
# ---------------------------------------------------------

import sys
from lexer import tokenize
from parser import Parser

def print_tokens(tokens):
    """
    This function prints the list of tokens in a readable format.
    Each token is displayed as (TOKEN_TYPE, value).
    """
    print("Tokens:")
    whitespace = ""
    for token in tokens:
        whitespace = " " * (9 - len(token[0]))
        print(f"  {token[0]}:{whitespace}{token[1]}")

def main():
    input_text = sys.stdin.read()

    # If the text is empty, we stop the program safely
    if not input_text.strip():
        return

    try:
        tokens = tokenize(input_text)

        my_parser = Parser(tokens)

        final_result = my_parser.parse()

        if "--tokens" in sys.argv:
            print("Final result : ")

        print(final_result)

        if "--tokens" in sys.argv:
            print()
            print_tokens(tokens)

    except Exception as error:
        print(f"Error encountered: {error}")

if __name__ == "__main__":
    main()
