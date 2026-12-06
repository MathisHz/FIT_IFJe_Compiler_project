#!/bin/bash
# Bash script for automated testing of the compiler project
# Author: Mathis Hernandez

run_test() {
    input=$1
    expected=$2
    result=$(echo "$input" | python3 main.py)

    if [ "$result" == "$expected" ]; then
        echo "[PASS] $input -> $result"
    else
        echo "[FAIL] Expected '$expected' but got '$result' for input '$input'"
    fi
}

run_test "add(5, mul(3, sub(10, pow(6, 4))))" "5 + 3 * (10 - 6^4)"
run_test "pow(pow(2,3),1)" "(2^3)^1"
run_test "tern(5e2, 2.7,1)" "5e2?2.7:1"
run_test "tern(1,tern(2, 3, 4) ,5)" "1?2?3:4:5"
run_test "/* comment */ add( 2 , 3 )" "2 + 3"
