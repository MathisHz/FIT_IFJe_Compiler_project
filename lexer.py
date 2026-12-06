# ---------------------------------------------------------
# Lexical Analyzer - Finite Automaton structure
# Author : Mathis Hernandez, 295585
# ---------------------------------------------------------

def tokenize(code):
    """
    Splits the input text into tokens using a Finite Automaton (FSM).
    Returns a list of tuples: (TOKEN_TYPE, value).
    """
    tokens = []
    state = 'START'
    buffer = ''

    # We add a trailing space so the automaton cleanly finishes the last token
    code = code + ' '
    i = 0

    while i < len(code):
        char = code[i]

        # --- STATE: START ---
        if state == 'START':
            if char.isspace():
                i += 1
            elif char == '(':
                tokens.append(('LPAREN', '('))
                i += 1
            elif char == ')':
                tokens.append(('RPAREN', ')'))
                i += 1
            elif char == ',':
                tokens.append(('COMMA', ','))
                i += 1
            elif char.isalpha() or char == '_':
                buffer = char
                state = 'FUNCTION'
                i += 1
            elif char in '+-':
                buffer = char
                state = 'SIGN'
                i += 1
            elif char.isdigit():
                buffer = char
                state = 'INT'
                i += 1
            elif char == '/':
                state = 'SLASH'
                i += 1
            else:
                raise SyntaxError(f"Lexical error: unexpected character '{char}' at position {i}")

        # --- STATE: FUNCTION NAME (add, sub, tern) ---
        elif state == 'FUNCTION':
            if char.isalnum() or char == '_':
                buffer += char
                i += 1
            else:
                tokens.append(('FUNCTION', buffer))
                buffer = ''
                state = 'START'
                # we do not increment i here, so 'char' is re-read in START

        # --- STATES FOR NUMBERS ---
        # Grammar: <optional-sign> <digits> <optional-fraction> <optional-exponent>
        elif state == 'SIGN':
            if char.isdigit():
                buffer += char
                state = 'INT'
                i += 1
            else:
                raise SyntaxError(f"Lexical error: expected digit after '{buffer}' at position {i}")

        elif state == 'INT':
            if char.isdigit():
                buffer += char
                i += 1
            elif char == '.':
                buffer += char
                state = 'DOT'
                i += 1
            elif char == 'e':
                buffer += char
                state = 'EXP'
                i += 1
            else:
                tokens.append(('NUMBER', buffer))
                buffer = ''
                state = 'START'

        elif state == 'DOT':
            if char.isdigit():
                buffer += char
                state = 'FRAC'
                i += 1
            else:
                raise SyntaxError(f"Lexical error: expected digit after '.' at position {i}")

        elif state == 'FRAC':
            if char.isdigit():
                buffer += char
                i += 1
            elif char == 'e':
                buffer += char
                state = 'EXP'
                i += 1
            else:
                tokens.append(('NUMBER', buffer))
                buffer = ''
                state = 'START'

        elif state == 'EXP':
            if char in '+-':
                buffer += char
                state = 'EXP_SIGN'
                i += 1
            elif char.isdigit():
                buffer += char
                state = 'EXP_DIGITS'
                i += 1
            else:
                raise SyntaxError(f"Lexical error: expected sign or digit after 'e' at position {i}")

        elif state == 'EXP_SIGN':
            if char.isdigit():
                buffer += char
                state = 'EXP_DIGITS'
                i += 1
            else:
                raise SyntaxError(f"Lexical error: expected digit after exponent sign at position {i}")

        elif state == 'EXP_DIGITS':
            if char.isdigit():
                buffer += char
                i += 1
            else:
                tokens.append(('NUMBER', buffer))
                buffer = ''
                state = 'START'

        # --- STATES FOR BLOCK COMMENTS /* ... */ ---
        elif state == 'SLASH':
            if char == '*':
                state = 'COMMENT'
                i += 1
            else:
                raise SyntaxError(f"Lexical error: expected '*' after '/' at position {i}")

        elif state == 'COMMENT':
            if char == '*':
                state = 'COMMENT_STAR'
            i += 1

        elif state == 'COMMENT_STAR':
            if char == '/':
                state = 'START'
            elif char == '*':
                state = 'COMMENT_STAR'  # Stay here in case of "**/"
            else:
                state = 'COMMENT'
            i += 1

    # If the loop ends while still inside a comment, it was never closed
    if state != 'START':
        raise SyntaxError("Lexical error: unclosed block comment")

    return tokens
