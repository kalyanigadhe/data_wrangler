"""
Data Structures Mini-Project
Project Title: The "Data Wrangler" Analytics Tool

This program cleans a messy user dataset and demonstrates:
Strings, Lists, Tuples, Sets, and Dictionaries.
"""

# ------------------------------------------------------------
# 1. STRINGS AND STRING METHODS
# ------------------------------------------------------------

raw_data = """
 Alice , alice@email.com , 24
 bob@email.com , 30
 Bob , , 30
 CHARLIE, charlie@email.com, 24
 Alice , alice@email.com , 24
 David , david@blocked.com , 28
 Eve , eve@email.com , 22
"""

print("=" * 60)
print("DATA WRANGLER - USER DATA ANALYTICS")
print("=" * 60)

print("\n1. STRING CLEANING")
print("-" * 60)

users = []

# Split the raw text into lines, then split each line into fields.
for line in raw_data.strip().split("\n"):
    fields = [item.strip() for item in line.split(",")]

    # Ignore completely empty lines.
    if not fields or all(item == "" for item in fields):
        continue

    # Keep only rows that contain a name and an age.
    # A missing email is allowed, so it can be identified later.
    if len(fields) == 3:
        name, email, age_text = fields
    elif len(fields) == 2:
        # Handles a row with a missing name or email.
        name, email, age_text = "", fields[0], fields[1]
    else:
        print("Skipping invalid row:", line)
        continue

    name = name.strip().title()
    email = email.strip().lower()
    age_text = age_text.strip()

    if not age_text.isdigit():
        print("Skipping row with invalid age:", line)
        continue

    users.append({
        "name": name,
        "email": email,
        "age": int(age_text)
    })

for user in users:
    print(user)

# ------------------------------------------------------------
# 2. LISTS AND LIST COMPREHENSIONS
# ------------------------------------------------------------

print("\n2. LIST PROCESSING")
print("-" * 60)

names = [user["name"] for user in users if user["name"]]
print("Cleaned names:", names)

# List comprehension: select names that have a valid-looking email.
valid_email_users = [
    user["name"]
    for user in users
    if user["name"] and "@" in user["email"] and "." in user["email"].split("@")[-1]
]
print("Users with valid email addresses:", valid_email_users)

# Demonstrate list methods.
names.append("Frank")       # append() adds an item.
names.sort()                # sort() arranges items alphabetically.
print("Names after append() and sort():", names)

if "Frank" in names:
    names.remove("Frank")   # remove() deletes a matching item.
print("Names after remove():", names)

# Remove duplicate user records by keeping the first occurrence.
unique_users = []
seen = set()
for user in users:
    key = (user["name"], user["email"], user["age"])
    if key not in seen:
        unique_users.append(user)
        seen.add(key)

# ------------------------------------------------------------
# 3. TUPLES
# ------------------------------------------------------------

print("\n3. TUPLE CONFIGURATION")
print("-" * 60)

CONFIG = (100, "Guest", "v1.2")
record_limit, default_role, version = CONFIG  # Tuple unpacking.

print("Configuration tuple:", CONFIG)
print("Record limit:", record_limit)
print("Default role:", default_role)
print("Version:", version)
print("Count of 'Guest':", CONFIG.count("Guest"))
print("Index of version:", CONFIG.index("v1.2"))

# ------------------------------------------------------------
# 4. SETS AND SET METHODS
# ------------------------------------------------------------

print("\n4. SET OPERATIONS")
print("-" * 60)

email_domains = {
    user["email"].split("@")[-1]
    for user in unique_users
    if "@" in user["email"] and "." in user["email"].split("@")[-1]
}

banned_domains = {"blocked.com", "spam.com"}

allowed_domains = email_domains.difference(banned_domains)
banned_domains_found = email_domains.intersection(banned_domains)

print("Unique email domains:", email_domains)
print("Banned domains:", banned_domains)
print("Allowed domains:", allowed_domains)
print("Banned domains found in the data:", banned_domains_found)

# ------------------------------------------------------------
# 5. DICTIONARIES AND DICTIONARY COMPREHENSIONS
# ------------------------------------------------------------

print("\n5. DICTIONARY ANALYSIS")
print("-" * 60)

# Map each non-empty user name to the user's age.
age_by_name = {
    user["name"]: user["age"]
    for user in unique_users
    if user["name"]
}
print("Name-to-age dictionary:", age_by_name)

# Dictionary comprehension: True means age is over 25.
over_25 = {
    name: age > 25
    for name, age in age_by_name.items()
}

print("\nAge category summary:")
for name, is_over_25 in over_25.items():
    category = "Over 25" if is_over_25 else "25 or below"
    print(f"{name:<12} : {category}")

# ------------------------------------------------------------
# FINAL SUMMARY
# ------------------------------------------------------------

print("\n6. FINAL STATISTICS")
print("-" * 60)
print("Total valid records:", len(users))
print("Unique user records:", len(unique_users))
print("Users with valid email addresses:", len(valid_email_users))
print("Number of unique email domains:", len(email_domains))
print("Number of banned domains found:", len(banned_domains_found))
print("\nProject completed successfully.")
