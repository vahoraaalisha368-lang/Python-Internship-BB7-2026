from functools import wraps
from io import StringIO
from contextlib import redirect_stdout

def shout(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        output = StringIO()

        with redirect_stdout(output):
            result = func(*args, **kwargs)

        print(output.getvalue().upper(), end="")
        return result

    return wrapper


@shout
def greet():
    print("hello world")


def count_calls(func):
    count = 0

    @wraps(func)
    def wrapper(*args, **kwargs):
        nonlocal count
        count += 1
        print("Function called:", count)
        return func(*args, **kwargs)

    return wrapper


@count_calls
def display_menu():
    print("Welcome to Menu")

def only_positive(func):
    @wraps(func)
    def wrapper(a, b):
        if a < 0 or b < 0:
            print("Negative input not allowed")
            return None

        return func(a, b)

    return wrapper


@only_positive
def add(a, b):
    return a + b


def greet_with(name):

    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):
            print(f"Hello, {name}! Before execution")

            result = func(*args, **kwargs)

            print(f"Goodbye, {name}! After execution")
            return result

        return wrapper

    return decorator


@greet_with("Student")
def show_report():
    print("Generating report...")


print("\n--- TASK 2 ---")
greet()

print("\n--- TASK 3 ---")
display_menu()
display_menu()
display_menu()

print("\n--- TASK 4 ---")
print("Addition:", add(10, 20))
add(-5, 10)

print("\n--- TASK 5 ---")
show_report()