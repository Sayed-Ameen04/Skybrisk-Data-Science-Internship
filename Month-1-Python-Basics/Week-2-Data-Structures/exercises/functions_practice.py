# practice with functions, lambda, recursion and list comprehension

def sum_of_squares(numbers):
    total = 0
    for n in numbers:
        total += n * n
    return total


def filter_even(numbers):
    return [n for n in numbers if n % 2 == 0]


def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print("sum of squares:", sum_of_squares(nums))
print("even numbers:", filter_even(nums))
print("factorial of 5:", factorial(5))
print("first 8 fibonacci numbers:", [fibonacci(i) for i in range(8)])

# lambda
square = lambda x: x * x
print("square of 7:", square(7))

students = [("Asha", 82), ("Ravi", 67), ("Priya", 91), ("Neha", 75)]
by_marks = sorted(students, key=lambda s: s[1], reverse=True)
print("sorted by marks:", by_marks)

# list comprehension
squares = [n * n for n in nums]
big_squares = [n * n for n in nums if n * n > 20]
upper_names = [name.upper() for name, marks in students]
print("squares:", squares)
print("squares above 20:", big_squares)
print("names:", upper_names)