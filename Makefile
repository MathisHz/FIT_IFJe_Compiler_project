all:
	@echo ""
	@echo "------------------------------------------"
	@echo " VUT FIT - Formal Languages and Compilers"
	@echo " Compiler Project - 2026/2027"
	@echo "------------------------------------------"
	@echo ""
	@echo "- Use 'make run' to run the compiler."
	@echo "    Example with a test file : make run < tests/input1.txt"
	@echo "    Example via standard input : echo 'add(5, mul(3, sub(10, pow(6, 4))))' | make run "
	@echo ""
	@echo "- Replace 'run' with 'runext' in the previous command to run the compiler and print the generated tokens."
	@echo ""
	@echo "- Use 'make test' to run the automated tests."
	@echo ""
	@echo "- Use 'make itest' to run the interactive tests."
	@echo ""
	@echo "- Use 'make clean' to clean up the project (erase __pycache__)."
	@echo ""

run:
	@python3 main.py

runext:
	@python3 main.py --tokens

test:
	@echo "Running automated testing :"
	@./tests/automated_testing.sh

itest:
	@echo "Running interactive testing :"
	@./tests/interactive_testing.sh

clean:
	@rm -rf __pycache__
