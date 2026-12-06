# ---------------------------------------------------------
# Parser file that reads the token list and builds the mathematical expression string
# using the structure of a Context-Free Grammar (CFG) and a Recursive Descent Parser.
# Author : Mathis Hernandez, 295585
# ---------------------------------------------------------

# Dictionary of the operators containing: (Symbol, Precedence, Associativity)
# The higher the precedence number, the stronger the operation.
OPERATORS = {
    'tern': ('?', 1, 'Right'),
    'add':  ('+', 2, 'Left'),
    'sub':  ('-', 2, 'Left'),
    'mul':  ('*', 3, 'Left'),
    'div':  ('/', 3, 'Left'),
    'mod':  ('%', 3, 'Left'),
    'pow':  ('^', 4, 'Right')
}

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens # List of tokens to parse
        self.pos = 0  # current position in the token list, initially set to 0

    def current_token(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def parse(self):
        # The main call that starts the whole process
        final_text, _ = self.parse_expression()
        return final_text

    def format_argument(self, arg_text, arg_prec, parent_prec, is_right_side, parent_assoc):
        """
        Function that decides if we need to wrap the argument in parentheses.
        """
        # A number always has a precedence of 5 (the max), it will never need brackets.
        if arg_prec == 5:
            return arg_text

        # If the child is weaker than the parent, we need brackets.
        if arg_prec < parent_prec:
            return "(" + arg_text + ")"

        # If they have the exact same precedence, we check the associativity.
        if arg_prec == parent_prec:
            if parent_assoc == 'Left' and is_right_side:
                return "(" + arg_text + ")"
            if parent_assoc == 'Right' and not is_right_side:
                return "(" + arg_text + ")"

        return arg_text

    def parse_expression(self):
        """
        Recursive function that reads a piece of the equation.
        Returns the generated text, and the precedence level of that text.
        """
        token = self.current_token()
        token_type = token[0]
        value = token[1]

        self.pos += 1  # We move to the next word

        if token_type == 'NUMBER':
            return value, 5

        if token_type == 'FUNCTION':
            func_name = value
            self.pos += 1  # We skip the '('

            # We read all the arguments inside the function
            arguments = []

            # We read the first argument
            arg_text, arg_prec = self.parse_expression()
            arguments.append((arg_text, arg_prec))

            # While there is a comma, we read the next argument
            while self.current_token() and self.current_token()[0] == 'COMMA':
                self.pos += 1  # We skip the ','
                arg_text, arg_prec = self.parse_expression()
                arguments.append((arg_text, arg_prec))

            self.pos += 1  # We skip the ')'

            # --- Transforming into mathematical text ---
            symbol, precedence, assoc = OPERATORS[func_name]

            if func_name == 'tern':
                # tern has 3 arguments: x, y, z
                x = self.format_argument(arguments[0][0], arguments[0][1], precedence, is_right_side=False, parent_assoc=assoc)
                y = arguments[1][0]  # The middle part of a ternary operator never takes brackets
                z = self.format_argument(arguments[2][0], arguments[2][1], precedence, is_right_side=True, parent_assoc=assoc)
                result = f"{x}?{y}:{z}"

            elif func_name == 'pow':
                left = self.format_argument(arguments[0][0], arguments[0][1], precedence, is_right_side=False, parent_assoc=assoc)
                right = self.format_argument(arguments[1][0], arguments[1][1], precedence, is_right_side=True, parent_assoc=assoc)
                result = f"{left}^{right}"

            else:
                # Other operators (add, sub, mul...) have spaces (e.g., 5 + 3)
                left = self.format_argument(arguments[0][0], arguments[0][1], precedence, is_right_side=False, parent_assoc=assoc)
                right = self.format_argument(arguments[1][0], arguments[1][1], precedence, is_right_side=True, parent_assoc=assoc)
                result = f"{left} {symbol} {right}"

            return result, precedence
