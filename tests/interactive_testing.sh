#!/bin/bash
# Bash script for interactive testing of the compiler project
# Author: Mathis Hernandez

echo "Type expressions to parse and translate"
echo "Type 'exit' to quit"

while true; do
    read -p "> " user_input

    if [ "$user_input" == "exit" ]; then
        break
    fi

    if [ -n "$user_input" ]; then
        echo "$user_input" | python3 main.py
    fi
done