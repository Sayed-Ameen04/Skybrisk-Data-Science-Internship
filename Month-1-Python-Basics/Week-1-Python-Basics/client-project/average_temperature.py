# average temperature script - week 1 client project

temps = [28.5, 30.1, 27.8, 31.4, 29.6, 32.0, 26.9]

total = 0
for t in temps:
    total = total + t

average = total / len(temps)

highest = temps[0]
lowest = temps[0]
for t in temps:
    if t > highest:
        highest = t
    if t < lowest:
        lowest = t

hot_days = 0
for t in temps:
    if t >= 30:
        hot_days += 1

print("Temperatures:", temps)
print("Average:", round(average, 2))
print("Highest:", highest)
print("Lowest:", lowest)
print("Days 30 or above:", hot_days)