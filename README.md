# Formal Languages and Compilers — Compiler Project
**Author:** Mathis HERNANDEZ (xhernam00, 295585)  
**Environment:** Python 3 (standard library `sys` only), tested on `merlin.fit.vutbr.cz`  
**Github repository:** https://github.com/MathisHz/FIT_IFJe_Compiler_project

## 1. Running the Project
No compilation or external libraries are required. From the project root on `merlin.fit.vutbr.cz`:
- **Run (result only):** `make run < tests/input1.txt` or `echo "add(5, mul(3, 2))" | python3 main.py`
- **Extended mode (result + tokens):** `make runext < tests/input1.txt` or `python3 main.py --tokens < tests/input1.txt`
- **Automated / Interactive tests:** `make test` (`bash tests/automated_testing.sh`) | `make itest` (`bash tests/interactive_testing.sh`)
- **Clean cache:** `make clean` (`rm -rf __pycache__`)

## 2. Lexical Analysis (`lexer.py`)
Implemented in pure Python as a deterministic **Finite Automaton (FSM)** reading the input character by character:
- `START`: skips whitespace, emits `(`, `)`, `,` directly, and transitions to `FUNCTION`, `SIGN`, `INT`, or `SLASH`.
- `FUNCTION`: reads alphanumeric characters / `_` and emits a `FUNCTION` token.
- `SIGN` → `INT` → `DOT` → `FRAC` → `EXP` → `EXP_SIGN` → `EXP_DIGITS`: recognizes optional sign, integer, fraction, and scientific exponent.
- `SLASH` → `COMMENT` → `COMMENT_STAR` → `START`: ignores `/* ... */` block comments and reports unclosed comments.

<p align="center"> <img src="readme_pics/finite_automaton.jpg" alt="Finite Automaton" width="50%"> </p>

## 3. Syntax Analysis & Translation (`parser.py`)
Implemented in pure Python as a **Recursive Descent Parser** performing single-pass **Syntax-Directed Translation**. Each call to `parse_expression()` returns a `(formatted_string, precedence)` tuple bottom-up without allocating an explicit AST.

**Context-Free Grammar (CFG):**
```text
<expr>     ::= NUMBER | <bin-func> "(" <expr> "," <expr> ")" | "tern" "(" <expr> "," <expr> "," <expr> ")"
<bin-func> ::= "add" | "sub" | "mul" | "div" | "mod" | "pow"
```

**Precedence, Associativity & Minimal Brackets (`format_argument`):**

| Function(s) | Symbol(s) | Prec. | Assoc. | Format |
| :--- | :---: | :---: | :---: | :--- |
| `tern` | `? :` | 1 | Right | `x?y:z` |
| `add`, `sub` | `+`, `-` | 2 | Left | `x + y`, `x - y` |
| `mul`, `div`, `mod` | `*`, `/`, `%` | 3 | Left | `x * y`, `x / y`, `x % y` |
| `pow` | `^` | 4 | Right | `x^y` |
| *(Number)* | — | 5 | — | literal |

Brackets `(...)` are added around a child only if: (1) `child_prec < parent_prec`, or (2) `child_prec == parent_prec` with a **right child** of a left-associative parent or a **left child** of a right-associative parent. Standalone numbers (`prec = 5`) and the middle branch `y` of `tern(x, y, z)` are never wrapped.

<p align="center"><img src="readme_pics/descent_parsing_translation.jpg" alt="Recursive Descent Parsing" width="50%"></p>

## 4. Architecture & Limitations
- **Pipeline:** `main.py` (stdin/stdout, `--tokens` flag, error handling) → `lexer.py` (FSM) → `parser.py` (recursive descent).
- **Known Limitations:** Lexical errors (invalid characters, malformed numbers, unclosed comments) are caught by `lexer.py`. The parser assumes syntactically well-formed function calls (matching parentheses and valid argument counts).


## 5. References & AI Usage
To help me develop the project, I have used the [W3Schools Python Tutorial](https://www.w3schools.com/python/), [Python documentation of the sys library](https://docs.python.org/3/library/sys.html) and [W3Schools Markdown Tutorial](https://www.w3schools.io/file/markdown-introduction/)

I have used generative AI (Gemini) for :
- Explanation of some of the concepts that weren't clear to me (mainly Top-Down Parsing).
- Definition of the best file structure for the project.
- Troubleshooting syntax errors in the code.
- Code improvements and optimization ideas I hadn't thought of (`parser.py`).
- Bash syntax checking for the automated testing.

I am entirely responsible for designing and implementing the finite-state automaton, the context-free grammar, and the top-down recursive parser, as well as writing the Python code, test files, automatic testing script, Makefile, and README file.
