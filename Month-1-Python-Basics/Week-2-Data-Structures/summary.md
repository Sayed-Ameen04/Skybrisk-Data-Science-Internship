# Week 2 summary

This week I learned about Python data structures and functions: lists,
tuples, dictionaries, sets, functions, lambda, recursion and list
comprehension.

## What I learned
- Lists are ordered and can be changed, tuples cannot be changed.
- Dictionaries store key-value pairs, and .get() avoids errors for missing keys.
- Sets remove duplicates automatically and are quick for checking if
  something was already seen.
- Functions make the code reusable, and lambda is useful for short one-line
  functions, especially with sorted().
- Recursion needs a base case, otherwise it never stops (I tried it with
  factorial and fibonacci).
- List comprehension is a shorter way to write a for loop that builds a list.

## Programs I made
1. data_structures_practice.py: examples of lists, tuples, dicts and sets
2. functions_practice.py: sum of squares, filtering even numbers, factorial,
   fibonacci, lambda sorting and list comprehensions
3. clean_data.py (client project): cleans a messy list of records

## Client project
The script takes a list of records with messy names and cities, some missing
or impossible ages, and some duplicates. It does these steps:
1. Cleans the text (removes extra spaces, fixes capitalisation)
2. Removes invalid rows (empty name, missing age, age below 1 or above 100)
3. Removes duplicates using a set of (name, city) pairs
4. Prints the average age, the list of cities and the number of people per city

Out of 10 rows, 4 clean ones were left.

## Problems I ran into
The duplicates were not being detected at first, because "asha patil" and
"Asha Patil" looked different to Python. I fixed it by cleaning the text
before checking for duplicates. I also had to remember to check for None
before comparing the age, or the comparison gave an error.

## What I would improve
I want to load the data from a CSV file instead of typing it in the script,
which I will do next week with Pandas.