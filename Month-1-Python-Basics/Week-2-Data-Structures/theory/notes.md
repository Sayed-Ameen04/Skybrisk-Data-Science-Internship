# Week 2 notes: data structures and functions

## Lists
- Ordered and changeable: marks = [70, 85, 90]
- Useful methods: append(), remove(), sort(), len()
- Indexing starts at 0, and marks[-1] gives the last item
- Slicing: marks[0:2] gives the first two items

## Tuples
- Like lists but cannot be changed after creating them: point = (3, 4)
- Good for data that should stay fixed

## Dictionaries
- Store key-value pairs: student = {"name": "Asha", "age": 22}
- Access with student["name"], or student.get("city") which gives None
  instead of an error if the key is missing
- Loop with .items()

## Sets
- Unordered and no duplicates: set([1, 2, 2, 3]) gives {1, 2, 3}
- Handy for removing duplicates and checking if something was already seen

## Functions
- Defined with def, and return sends a value back
- Parameters can have default values: def greet(name="friend")

## Lambda functions
- Small one-line functions: square = lambda x: x * x
- Often used with sorted(), for example sorted(data, key=lambda r: r["age"])

## Recursion
- A function that calls itself
- Needs a base case, otherwise it never stops
- Example: factorial(n) = n * factorial(n - 1), and factorial(0) = 1

## List comprehension
- A short way to build a list: [x * x for x in nums if x > 2]
- Same as a for loop with an if, just written in one line