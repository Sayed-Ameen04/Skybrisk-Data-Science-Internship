# Week 1 notes: Python basics

## Variables and data types
A variable stores a value, like `age = 21` or `name = "Ravi"`.
The main types I worked with:
- int (whole numbers): 5
- float (decimals): 36.6
- str (text): "hello"
- bool (True or False)

I can check a type with type(x) and convert with int(), float() and str().

## Operators
- Arithmetic: + - * / // % **
- Comparison: == != < > <= >=
- Logical: and, or, not

Note: / gives a decimal answer, // gives a whole number (floor division),
and % gives the remainder.

## Input and output
- print() shows output on the screen
- input() takes what the user types, and it is always a string, so I need
  float() or int() before doing maths with it

## Conditional statements
if / elif / else lets the program choose what to run depending on a condition.

## Loops
- for loop: goes through each item in a list or a range()
- while loop: keeps running until its condition becomes False
- break stops the loop, continue skips to the next round