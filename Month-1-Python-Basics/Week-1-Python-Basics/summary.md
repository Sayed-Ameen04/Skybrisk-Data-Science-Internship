# Week 1 summary

This week I learned the basics of Python: variables, data types, operators,
input/output, if-else statements and loops.

## What I learned
- Variables hold values, and the main types I used were int, float, str and bool.
- input() always gives a string, so I had to use float() before doing any maths.
- if / elif / else lets the program choose what to do.
- for loops go through a list, and while loops keep going until I break out.

## Programs I made
1. Temperature converter (Celsius to Fahrenheit and back)
2. Calculator with a loop so it can be used again and again
3. Average temperature script (client project): finds the average, highest,
   lowest and the number of hot days from a list of temperatures

## Problems I ran into
At first my calculator gave an error when I added two numbers, because
input() returns text and Python could not do maths on it properly. I fixed
it by wrapping the input in float(). I also forgot to handle division by
zero, so I added an if check for it.

## What I would improve
Right now the programs crash if someone types a letter instead of a number.
Later I want to fix this using try/except.