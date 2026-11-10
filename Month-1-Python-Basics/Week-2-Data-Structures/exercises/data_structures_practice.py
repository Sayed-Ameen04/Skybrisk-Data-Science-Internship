# practice with lists, tuples, dictionaries and sets

# lists
nums = [5, 3, 8, 1, 9, 3]
nums.append(7)
nums.remove(8)
print("list:", nums)
print("sorted:", sorted(nums))
print("first three:", nums[:3])
print("last item:", nums[-1])

# tuples
point = (3, 4)
x, y = point
print("tuple:", point, "x =", x, "y =", y)

# dictionaries
student = {"name": "Asha", "age": 22, "course": "Data Science"}
student["city"] = "Pune"
for key, value in student.items():
    print(key, "->", value)
print("grade:", student.get("grade", "not available"))

# sets
with_duplicates = [1, 2, 2, 3, 3, 3, 4]
unique = set(with_duplicates)
print("unique values:", unique)

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print("common:", a & b)
print("all:", a | b)
print("only in a:", a - b)