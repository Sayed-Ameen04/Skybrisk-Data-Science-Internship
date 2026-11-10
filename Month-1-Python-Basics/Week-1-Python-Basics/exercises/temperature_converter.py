# celsius <-> fahrenheit converter

print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")
choice = input("Enter 1 or 2: ")

temp = float(input("Enter temperature: "))

if choice == "1":
    result = temp * 9 / 5 + 32
    print(temp, "C =", round(result, 1), "F")
elif choice == "2":
    result = (temp - 32) * 5 / 9
    print(temp, "F =", round(result, 1), "C")
else:
    print("wrong choice")