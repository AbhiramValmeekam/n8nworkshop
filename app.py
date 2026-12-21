
import sqlite3

# Hardcoded credentials
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "demo123"

def login(username, password):
    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        return "Login successful"
    return "Invalid credentials"


# SQL injection vulnerability
def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)

    return cursor.fetchall()


# Division by zero
def calculate_average(numbers):
    return sum(numbers) / len(numbers)


# Mutable default argument
def add_item(item, items=[]):
    items.append(item)
    return items


# Inefficient duplicate removal
def remove_duplicates(numbers):
    result = []

    for number in numbers:
        if number not in result:
            result.append(number)

    return result


# Incorrect boundary condition
def is_eligible(age):
    if age > 18:
        return True
    return False


# Missing exception handling
def read_file(filename):
    file = open(filename, "r")
    return file.read()


# Off-by-one index error
def get_last_item(items):
    return items[len(items)]


# Unsafe eval usage
def evaluate_expression(expr):
    return eval(expr)


# Logic bug: fails when all numbers are negative
def find_max(numbers):
    max_num = 0
    for n in numbers:
        if n > max_num:
            max_num = n
    return max_num


# Bug: modifying a list while iterating skips elements
def remove_evens(numbers):
    for n in numbers:
        if n % 2 == 0:
            numbers.remove(n)
    return numbers


# Bug: bare except silently swallows all errors
def parse_age(value):
    try:
        return int(value)
    except:
        return 0


# Bug: using 'is' instead of '==' to compare strings
def is_admin_role(role):
    return role is "admin"


# Bug: unguarded dict lookup raises KeyError if key is missing
def get_user_email(user):
    return user["email"].lower()


# Bug: adds discount instead of subtracting it
def apply_discount(price, discount_percent):
    return price + (price * discount_percent / 100)


# Bug: missing return statement (always returns None)
def double_value(x):
    result = x * 2


# Bug: direct floating-point equality check fails due to precision
def amounts_match(a, b, total):
    return (a + b) == total


# Bug: aliasing instead of copying mutates the caller's list
def add_backup_item(original, item):
    backup = original
    backup.append(item)
    return backup


print(login("admin", "demo123"))
print(calculate_average([]))
print(add_item("Apple"))
print(add_item("Banana"))
print(is_eligible(18))
print(get_last_item([1, 2, 3]))
print(evaluate_expression("2 + 2"))
print(find_max([-5, -2, -10]))
print(remove_evens([2, 4, 6, 7]))
print(parse_age("abc"))
print(is_admin_role("admin"))
print(get_user_email({"name": "Alice"}))
print(apply_discount(100, 20))
print(double_value(5))
print(amounts_match(0.1, 0.2, 0.3))
print(add_backup_item([1, 2], 3))
