# data cleaning script - week 2 client project
# steps: tidy the text, remove invalid rows, remove duplicates, then summarise

raw_data = [
    {"name": "asha patil", "age": 22, "city": "Pune"},
    {"name": "Ravi Kumar ", "age": 25, "city": "mumbai"},
    {"name": "Asha Patil", "age": 22, "city": "Pune"},
    {"name": "Sneha Joshi", "age": None, "city": "Nashik"},
    {"name": "", "age": 30, "city": "Pune"},
    {"name": "Omkar Shinde", "age": -4, "city": "Thane"},
    {"name": "Priya Nair", "age": 28, "city": "Mumbai"},
    {"name": "ravi kumar", "age": 25, "city": "Mumbai"},
    {"name": "Karan Mehta", "age": 240, "city": "Nagpur"},
    {"name": "Neha Desai", "age": 31, "city": "  pune"},
]


def clean_text(text):
    # removes extra spaces and fixes capitalisation
    return text.strip().title()


def clean_record(record):
    return {
        "name": clean_text(record["name"]),
        "age": record["age"],
        "city": clean_text(record["city"]),
    }


def is_valid(record):
    # a row is valid if it has a name and a sensible age
    if record["name"] == "":
        return False
    if record["age"] is None:
        return False
    if record["age"] <= 0 or record["age"] > 100:
        return False
    return True


def remove_duplicates(records):
    seen = set()
    unique = []
    for r in records:
        key = (r["name"], r["city"])
        if key not in seen:
            seen.add(key)
            unique.append(r)
    return unique


# step 1: tidy the text
cleaned = [clean_record(r) for r in raw_data]

# step 2: remove invalid rows
valid = [r for r in cleaned if is_valid(r)]

# step 3: remove duplicates
final_data = remove_duplicates(valid)

print("Rows at start:", len(raw_data))
print("Rows after removing invalid:", len(valid))
print("Rows after removing duplicates:", len(final_data))
print()

# step 4: simple summary of the clean data
ages = [r["age"] for r in final_data]
print("Average age:", sum(ages) / len(ages))

cities = set(r["city"] for r in final_data)
print("Cities:", sorted(cities))

city_count = {}
for r in final_data:
    city = r["city"]
    if city in city_count:
        city_count[city] += 1
    else:
        city_count[city] = 1
print("People per city:", city_count)

print()
print("Cleaned data sorted by age:")
for r in sorted(final_data, key=lambda r: r["age"]):
    print(r["name"], "|", r["age"], "|", r["city"])