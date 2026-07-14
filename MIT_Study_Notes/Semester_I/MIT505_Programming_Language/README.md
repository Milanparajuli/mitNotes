# MIT505 - Programming Language (Python)

## Course Overview

**Course Description:** This course covers Python programming from fundamentals to advanced data processing. Students learn procedural programming, object-oriented programming, essential libraries (NumPy, Pandas, Matplotlib), and data processing techniques for real-world applications.

**Course Objectives:**
- Master Python syntax, data types, and control structures
- Implement object-oriented programming concepts in Python
- Utilize NumPy, Pandas, and Matplotlib for data analysis
- Perform data loading, wrangling, aggregation, and transformation
- Develop practical programming skills for data-centric applications

**Marks Distribution (TU Examination):**
- **Full Marks:** 100
- **Pass Marks:** 45
- **Internal Assessment:** 30% (Assignments, Quizzes, Practical/Viva)
- **Final Examination:** 70%
- **Question Pattern:**
  - Group A: Multiple Choice Questions (10 × 1 = 10 marks)
  - Group B: Short Answer Questions (6 × 5 = 30 marks)
  - Group C: Long Answer Questions (3 × 10 = 30 marks)
  - Group D: Programming/Case Study (1 × 10 = 10 marks)

**Prerequisites:** Basic programming concepts, logic building

**Recommended Textbooks:**
1. "Python for Everybody" - Charles Severance
2. "Python Crash Course" - Eric Matthes (3rd ed.)
3. "Python for Data Analysis" - Wes McKinney (3rd ed.)
4. "Learning Python" - Mark Lutz (5th ed.)

---

# Unit 1: Procedural Python (12 Hrs)

## 1.1 Python Tokens

### Token Types:
- **Keywords:** Reserved words (if, else, for, while, def, class, return, import, from, etc.)
- **Identifiers:** Names for variables, functions, classes (letters, digits, underscore; not starting with digit)
- **Literals:** Constants (42, 3.14, "hello", True, None)
- **Operators:** +, -, *, /, //, %, **, =, ==, !=, <, >, <=, >=, and, or, not
- **Delimiters:** (), [], {}, :, ;, ,, ., @, ->, =

### Python Code Conventions:
```python
# Comments start with #
"""Docstrings for documentation"""

# Indentation is meaningful (4 spaces per level)
if True:
    print("Indented")  # This is inside the if block
print("Outside")       # Back to outer level
```

## 1.2 Data Types

### Immutable Types:
```python
# Numbers
x = 42          # int (unbounded)
y = 3.14        # float (double precision)
z = 1 + 2j      # complex

# Strings
s1 = 'single quotes'
s2 = "double quotes"
s3 = '''multi
line string'''
s4 = f"value: {x}"  # f-string (Python 3.6+)

# Boolean
t = True
f = False

# NoneType
n = None

# Tuple
tup = (1, 2, 3)
```

### Mutable Types:
```python
# List
lst = [1, 2, 3, "apple", True]

# Set
st = {1, 2, 3, 3, 2}  # {1, 2, 3} - duplicates removed

# Dictionary
d = {"name": "Ram", "age": 25, "scores": [85, 90, 78]}

# Bytearray (mutable bytes)
ba = bytearray(b"hello")
```

### Type Checking and Conversion:
```python
type(x)           # <class 'int'>
isinstance(x, int)  # True

int("42")         # String to int
str(42)           # int to string
float("3.14")     # String to float
list("hello")     # ['h', 'e', 'l', 'l', 'o']
tuple([1, 2])     # (1, 2)
```

## 1.3 Control Flow

### Conditional Statements:
```python
# if-elif-else
x = 75
if x >= 90:
    grade = "A"
elif x >= 80:
    grade = "B"
elif x >= 70:
    grade = "C"
elif x >= 60:
    grade = "D"
else:
    grade = "F"

# Ternary operator
status = "pass" if x >= 40 else "fail"

# Match-case (Python 3.10+)
match grade:
    case "A" | "B":  print("Excellent")
    case "C":         print("Good")
    case "D":         print("Pass")
    case _:           print("Fail")
```

### Loops:
```python
# for loop (definite iteration)
for i in range(5):       # 0, 1, 2, 3, 4
    print(i)

for i in range(2, 10, 2):  # 2, 4, 6, 8
    print(i)

for idx, val in enumerate(items):
    print(idx, val)

for key, value in dict.items():
    print(key, value)

# while loop (indefinite iteration)
count = 0
while count < 5:
    print(count)
    count += 1

# Loop control
break     # Exit loop
continue  # Skip to next iteration
else:     # Executes if loop didn't break
```

## 1.4 Functions

### Function Definition:
```python
def function_name(param1, param2=default_value):
    """Docstring describing the function."""
    result = param1 + param2
    return result

# Call
result = function_name(10, 20)
```

### Parameter Types:
```python
# Positional + Default
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

# *args (variable positional arguments -> tuple)
def sum_all(*args):
    return sum(args)

# **kwargs (variable keyword arguments -> dict)
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

# Keyword-only arguments
def f(a, b, *, c, d):  # c and d must be keyword arguments
    pass

# Positional-only (Python 3.8+)
def f(a, b, /, c, d):  # a, b must be positional
    pass
```

### Lambda Functions:
```python
# Anonymous function
square = lambda x: x ** 2
print(square(5))  # 25

# Common use: sorting
students.sort(key=lambda s: s["grade"])
```

### Scope Rules (LEGB):
```python
# L: Local - inside current function
# E: Enclosing - outer functions
# G: Global - module level
# B: Built-in - Python builtins

x = 10  # Global

def outer():
    y = 20  # Enclosing
    def inner():
        z = 30  # Local
        print(x, y, z)  # 10, 20, 30

    nonlocal y  # Modify enclosing scope
    y = 25
    return inner
```

### Recursion:
```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
```

## 1.5 Strings

### String Operations:
```python
s = "  Hello, Python World!  "

# Basic
len(s)             # Length
s.lower()          # "  hello, python world!  "
s.upper()          # "  HELLO, PYTHON WORLD!  "
s.strip()          # "Hello, Python World!" (remove whitespace)
s.split()          # ["Hello,", "Python", "World!"]
s.split(",")       # ["  Hello", " Python World!  "]
", ".join(["a", "b", "c"])  # "a, b, c"

# Searching
s.find("Python")   # 10 (index, -1 if not found)
s.count("o")       # 2
s.startswith("  ") # True
s.endswith("!  ")  # True

# Replacement
s.replace("World", "Nepal")  # "  Hello, Python Nepal!  "

# Checking
"abc".isalpha()    # True
"123".isdigit()    # True
"abc123".isalnum() # True

# Slicing (also works for lists, tuples)
s = "Python"
s[0]      # 'P'
s[-1]     # 'n'
s[1:4]    # 'yth'
s[:3]     # 'Pyt'
s[3:]     # 'hon'
s[::2]    # 'Pto' (step)
s[::-1]   # 'nohtyP' (reverse)
```

## 1.6 Lists

### List Operations:
```python
# Creation
lst = [1, 2, 3]
lst2 = list(range(5))  # [0, 1, 2, 3, 4]
lst3 = [x**2 for x in range(5)]  # [0, 1, 4, 9, 16] (list comprehension)

# Accessing
lst[0]      # First element
lst[-1]     # Last element
lst[1:3]    # Sublist

# Modification
lst.append(4)     # [1, 2, 3, 4]
lst.insert(0, 0)  # [0, 1, 2, 3, 4]
lst.pop()         # Remove and return last: 4
lst.pop(0)        # Remove and return index 0: 0
lst.remove(2)     # Remove first occurrence of 2
lst.sort()        # In-place sort
lst.reverse()     # In-place reverse

# List comprehensions
squares = [x**2 for x in range(10) if x % 2 == 0]
# [0, 4, 16, 36, 64]

# Nested list comprehension
matrix = [[i+j for j in range(3)] for i in range(3)]
# [[0, 1, 2], [1, 2, 3], [2, 3, 4]]
```

## 1.7 Tuples

```python
# Immutable ordered collection
tup = (1, 2, 3)
single = (1,)     # Singleton tuple (comma required)
no_paren = 1, 2, 3  # Tuple packing

# Operations
tup[0]           # 1
tup[1:3]         # (2, 3)
len(tup)         # 3
tup.count(1)     # 1
tup.index(2)     # 1

# Tuple unpacking
a, b, c = (1, 2, 3)
x, *rest = (1, 2, 3, 4)  # x=1, rest=[2, 3, 4]

# Swapping
a, b = b, a

# When to use tuples:
# - Represent fixed data (coordinates, RGB values)
# - Dictionary keys (tuples are hashable)
# - Multiple return values from functions
```

## 1.8 Sets

```python
# Unordered collection of unique elements
st = {1, 2, 3, 3, 2}  # {1, 2, 3}
empty_set = set()     # {} is empty dict

# Operations
st.add(4)          # {1, 2, 3, 4}
st.remove(3)       # Raises KeyError if missing
st.discard(3)      # No error if missing
popped = st.pop()  # Remove and return arbitrary element
st.clear()         # Empty the set

# Set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

a | b  # Union: {1, 2, 3, 4, 5, 6}
a & b  # Intersection: {3, 4}
a - b  # Difference: {1, 2}
a ^ b  # Symmetric difference: {1, 2, 5, 6}
a <= b # Subset check
a >= b # Superset check

# Set comprehensions
even_squares = {x**2 for x in range(20) if x % 2 == 0}
```

## 1.9 Dictionaries

```python
# Key-value pairs
d = {"name": "Ram", "age": 25}
d2 = dict(name="Sita", age=24)
d3 = dict(zip(["a", "b"], [1, 2]))  # {"a": 1, "b": 2}

# Accessing
d["name"]           # "Ram" (raises KeyError if missing)
d.get("name")       # "Ram" (returns None if missing)
d.get("gender", "N/A")  # "N/A" (default value)
d.setdefault("key", "default")  # Set if missing

# Modification
d["email"] = "ram@example.com"  # Add/update
d.update({"phone": "12345", "age": 26})

# Deletion
del d["phone"]
d.pop("age")        # Remove and return value
d.popitem()         # Remove and return last (key, value)
d.clear()           # Empty

# Iteration
for key in d:              # Keys
    pass
for key in d.keys():       # Keys (explicit)
    pass
for value in d.values():   # Values
    pass
for key, value in d.items():  # Key-value pairs
    pass

# Dictionary comprehensions
squares = {x: x**2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# Merging (Python 3.9+)
merged = d | d2  # Merge two dicts
```

### Collection Comparison:
| Feature | List | Tuple | Set | Dict |
|---------|------|-------|-----|------|
| Ordered | Yes | Yes | No | Yes (3.7+) |
| Mutable | Yes | No | Yes | Yes |
| Duplicates | Yes | Yes | No | Keys: No, Values: Yes |
| Indexed | Yes (int) | Yes (int) | No | Yes (key) |
| Performance | O(1) access | O(1) access | O(1) membership | O(1) access |

---

# Unit 2: OOP Python (10 Hrs)

## 2.1 Class Definition and Objects

```python
class Student:
    """Represents a university student."""
    
    # Class variable (shared by all instances)
    university = "Tribhuvan University"
    
    def __init__(self, name, roll_no, grade):
        """Constructor - called when object is created."""
        self.name = name        # Instance variable
        self.roll_no = roll_no  # Instance variable
        self.grade = grade      # Instance variable
        self._attendance = 0    # Protected (convention)
        self.__marks = []       # Private (name mangling)
    
    # Instance method
    def display_info(self):
        return f"{self.name} (Roll: {self.roll_no}) - {self.grade}"
    
    # Another instance method
    def add_marks(self, *marks):
        self.__marks.extend(marks)
    
    def get_average(self):
        if self.__marks:
            return sum(self.__marks) / len(self.__marks)
        return 0.0

# Creating objects
ram = Student("Ram Sharma", 101, "A")
sita = Student("Sita Adhikari", 102, "B")

# Accessing attributes
print(ram.name)          # "Ram Sharma"
print(ram.university)    # "Tribhuvan University"
print(Student.university)  # "Tribhuvan University"

# Calling methods
print(ram.display_info())
ram.add_marks(85, 90, 78)
print(ram.get_average())  # 84.33
```

## 2.2 Inheritance

```python
# Single Inheritance
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def display(self):
        return f"{self.name}, {self.age} years old"

class Employee(Person):  # Employee inherits from Person
    def __init__(self, name, age, emp_id, salary):
        super().__init__(name, age)  # Call parent constructor
        self.emp_id = emp_id
        self.salary = salary
    
    def display(self):
        # Override parent method
        return f"{super().display()}, ID: {self.emp_id}, Salary: ${self.salary}"

emp = Employee("Ram", 30, "E001", 50000)
print(emp.display())  # "Ram, 30 years old, ID: E001, Salary: $50000"

# Multiple Inheritance
class Teacher:
    def __init__(self, subject):
        self.subject = subject
    
    def teach(self):
        return f"Teaching {self.subject}"

class Researcher:
    def __init__(self, field):
        self.field = field
    
    def research(self):
        return f"Researching {self.field}"

class Professor(Teacher, Researcher):
    def __init__(self, name, subject, field):
        Teacher.__init__(self, subject)
        Researcher.__init__(self, field)
        self.name = name
    
    def work(self):
        return f"{self.name}: {self.teach()} and {self.research()}"

# Method Resolution Order (MRO)
print(Professor.__mro__)
# (<class 'Professor'>, <class 'Teacher'>, <class 'Researcher'>, <class 'object'>)

# Multilevel Inheritance
class A: pass
class B(A): pass
class C(B): pass  # C inherits from B, which inherits from A
```

## 2.3 Polymorphism

```python
# Method Overriding (runtime polymorphism)
class Animal:
    def sound(self):
        return "Some sound"

class Dog(Animal):
    def sound(self):  # Override
        return "Woof!"

class Cat(Animal):
    def sound(self):  # Override
        return "Meow!"

def make_sound(animal):
    print(animal.sound())

make_sound(Dog())  # "Woof!"
make_sound(Cat())  # "Meow!"

# Duck Typing (Python's approach to polymorphism)
class Duck:
    def quack(self): return "Quack!"
class Person:
    def quack(self): return "Imitating duck!"

def make_it_quack(obj):
    print(obj.quack())

make_it_quack(Duck())    # "Quack!"
make_it_quack(Person())  # "Imitating duck!"

# Method Overloading (Python uses default args)
class Calculator:
    def add(self, a, b, c=0):  # Default argument simulates overloading
        return a + b + c
```

## 2.4 Exception Handling

```python
# Basic try-except
try:
    num = int(input("Enter a number: "))
    result = 10 / num
    print(f"Result: {result}")
except ValueError:
    print("That's not a valid number!")
except ZeroDivisionError:
    print("Cannot divide by zero!")
except Exception as e:
    print(f"An error occurred: {e}")
else:
    print("No exception occurred!")  # Runs if no exception
finally:
    print("This always runs")  # Cleanup code

# Raising exceptions
def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")
    if amount > balance:
        raise InsufficientFundsError("Insufficient balance")
    return balance - amount

# Custom exceptions
class InsufficientFundsError(Exception):
    """Raised when account has insufficient funds."""
    def __init__(self, message="Insufficient balance"):
        self.message = message
        super().__init__(self.message)

# Common exception hierarchy:
# BaseException
# ├── SystemExit
# ├── KeyboardInterrupt
# ├── GeneratorExit
# └── Exception
#     ├── StopIteration
#     ├── ArithmeticError
#     │   ├── ZeroDivisionError
#     │   └── OverflowError
#     ├── LookupError
#     │   ├── IndexError
#     │   └── KeyError
#     ├── ValueError
#     ├── TypeError
#     ├── IOError
#     └── ...
```

## 2.5 File Handling

```python
# Opening and reading files
# Mode: 'r' read, 'w' write (overwrite), 'a' append, 'x' exclusive create
#   'b' binary, 't' text (default), '+' read/write

# Best practice: using 'with' (auto-closes file)
with open("data.txt", "r", encoding="utf-8") as f:
    content = f.read()          # Read entire file
    line = f.readline()         # Read one line
    lines = f.readlines()       # Read all lines into list
    
    # Iterate over lines
    for line in f:
        print(line.strip())

# Writing files
with open("output.txt", "w") as f:
    f.write("Hello, World!\n")
    f.writelines(["Line 1\n", "Line 2\n"])

# Append to file
with open("log.txt", "a") as f:
    f.write("New log entry\n")

# Binary files
with open("image.jpg", "rb") as f:
    data = f.read(1024)  # Read 1024 bytes

with open("copy.jpg", "wb") as f:
    f.write(data)

# File and directory operations
import os
os.path.exists("file.txt")
os.path.isfile("file.txt")
os.path.isdir("dir")
os.listdir(".")
os.makedirs("path/to/dir", exist_ok=True)
os.remove("file.txt")
os.rename("old.txt", "new.txt")

# Path manipulation (Python 3.4+)
from pathlib import Path
p = Path("data/files/input.txt")
p.parent        # Path("data/files")
p.name          # "input.txt"
p.stem          # "input"
p.suffix        # ".txt"
p.exists()      # True/False
p.is_file()     # True/False
```

## 2.6 Regular Expressions (Regex)

```python
import re

# Common patterns
# .       - Any character except newline
# ^       - Start of string
# $       - End of string
# *       - 0 or more repetitions
# +       - 1 or more repetitions
# ?       - 0 or 1 repetition
# {n}     - Exactly n repetitions
# {n,}    - n or more
# {n,m}   - n to m repetitions
# []      - Character class
# |       - OR
# ()      - Group
# \d      - Digit [0-9]
# \w      - Word character [a-zA-Z0-9_]
# \s      - Whitespace
# \b      - Word boundary

text = "Contact: ram@example.com or call 01-4412345"

# re.match - Match at beginning of string
m = re.match(r"Contact", text)
if m: print(m.group())  # "Contact"

# re.search - Find first occurrence
m = re.search(r"\w+@\w+\.\w+", text)
if m: print(m.group())  # "ram@example.com"

# re.findall - Find all occurrences
emails = re.findall(r"\w+@\w+\.\w+", text)
print(emails)  # ["ram@example.com"]

# re.finditer - Iterator of matches
for m in re.finditer(r"\d+", text):
    print(m.group(), m.start(), m.end())

# re.sub - Replace
phone = re.sub(r"(\d{2})-(\d{7})", r"+977-\1-\2", text)
print(phone)  # "Contact: ram@example.com or call +977-01-4412345"

# re.split - Split by pattern
parts = re.split(r"[@\s,:.]+", text)
print(parts)  # ["Contact", "ram", "example", "com", "or", "call", "01-4412345"]

# Groups and named groups
pattern = r"(?P<name>\w+)@(?P<domain>\w+\.\w+)"
m = re.search(pattern, "Email: user@gmail.com")
if m:
    print(m.group("name"))    # "user"
    print(m.group("domain"))  # "gmail.com"

# Compile for reuse
phone_pattern = re.compile(r"\d{2,4}-\d{5,8}")
phones = phone_pattern.findall(text)

# Common validation patterns
EMAIL_PATTERN = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
PHONE_PATTERN = r"^\+?[\d\s-]{7,15}$"
URL_PATTERN = r"^https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(/.*)?$"

def validate_email(email):
    return bool(re.match(EMAIL_PATTERN, email))

def extract_nepali_phone(text):
    """Extract Nepal phone numbers: +977-XXXXXXXXX or 01-XXXXXXX"""
    pattern = r"(?:\+977[\s-]?)?\d{2,3}[\s-]?\d{5,8}"
    return re.findall(pattern, text)
```

## 2.7 Special Methods (Dunder Methods)

```python
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __str__(self):
        return f"Vector({self.x}, {self.y})"
    
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"
    
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    
    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)
    
    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)
    
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    
    def __lt__(self, other):
        return self.magnitude() < other.magnitude()
    
    def __len__(self):
        return 2
    
    def __getitem__(self, index):
        return (self.x, self.y)[index]
    
    def __call__(self):
        return f"Vector called: ({self.x}, {self.y})"
    
    def magnitude(self):
        return (self.x**2 + self.y**2)**0.5

v1 = Vector(3, 4)
v2 = Vector(1, 2)
print(v1 + v2)        # Vector(4, 6)
print(v1 * 2)         # Vector(6, 8)
print(v1[0])          # 3
print(len(v1))        # 2
print(v1())           # "Vector called: (3, 4)"
```

### Common Dunder Methods:
| Method | Purpose | Called By |
|--------|---------|-----------|
| `__init__` | Constructor | `obj = Class()` |
| `__str__` | String representation | `str(obj)`, `print(obj)` |
| `__repr__` | Debug representation | `repr(obj)` |
| `__len__` | Length | `len(obj)` |
| `__getitem__` | Indexing | `obj[key]` |
| `__setitem__` | Assignment | `obj[key] = val` |
| `__call__` | Callable | `obj()` |
| `__add__`, `__sub__`, `__mul__` | Arithmetic | `+`, `-`, `*` |
| `__eq__`, `__lt__`, `__gt__` | Comparison | `==`, `<`, `>` |
| `__enter__`, `__exit__` | Context manager | `with obj:` |
| `__iter__`, `__next__` | Iterator | `for x in obj:` |

---

# Unit 3: Libraries (10 Hrs)

## 3.1 NumPy

### Overview:
NumPy provides multi-dimensional array objects and fast numerical operations.

### Array Creation:
```python
import numpy as np

# From lists
arr = np.array([1, 2, 3, 4, 5])
arr2d = np.array([[1, 2, 3], [4, 5, 6]])

# Built-in arrays
zeros = np.zeros((3, 4))       # 3×4 array of zeros
ones = np.ones((2, 3))         # 2×3 array of ones
eye = np.eye(3)                 # 3×3 identity matrix
full = np.full((2, 2), 7)      # 2×2 array of 7s

# Ranges
seq = np.arange(0, 10, 2)      # [0, 2, 4, 6, 8]
lin = np.linspace(0, 1, 5)     # [0, 0.25, 0.5, 0.75, 1.0]

# Random
rand = np.random.random((2, 3))  # Uniform [0,1)
randn = np.random.randn(100)     # Normal distribution
randint = np.random.randint(0, 10, (3, 4))
```

### Array Attributes and Operations:
```python
arr = np.array([[1, 2, 3], [4, 5, 6]])

arr.shape        # (2, 3)
arr.ndim         # 2
arr.size         # 6
arr.dtype        # dtype('int64')
arr.itemsize     # 8 (bytes per element)

# Reshape
arr.reshape(3, 2)      # [[1,2],[3,4],[5,6]]
arr.ravel()            # Flatten: [1,2,3,4,5,6]
arr.T                  # Transpose: [[1,4],[2,5],[3,6]]

# Indexing and Slicing
arr[0, 1]              # 2
arr[:, 1]              # [2, 5] (second column)
arr[0:2, 0:2]          # [[1,2],[4,5]]
arr[arr > 3]           # Boolean indexing: [4, 5, 6]

# Vectorized operations (fast, no loops)
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

a + b     # [5, 7, 9]
a * b     # [4, 10, 18]
a ** 2    # [1, 4, 9]
np.sqrt(a)  # [1, 1.41, 1.73]
np.sin(a)
np.exp(a)
np.dot(a, b)  # Dot product: 32
```

### Universal Functions (ufunc):
```python
# Element-wise functions
np.add, np.subtract, np.multiply, np.divide
np.power, np.mod, np.sqrt, np.square
np.sin, np.cos, np.tan, np.arcsin, np.arccos
np.exp, np.log, np.log10, np.log2
np.abs, np.negative, np.sign
np.maximum, np.minimum
```

### Aggregation:
```python
arr = np.array([[1, 2, 3], [4, 5, 6]])

np.sum(arr)         # 21
np.sum(arr, axis=0)  # [5, 7, 9] (column-wise)
np.sum(arr, axis=1)  # [6, 15] (row-wise)

np.mean(arr)        # 3.5
np.median(arr)      # 3.5
np.std(arr)         # 1.71 (standard deviation)
np.var(arr)         # 2.92 (variance)
np.min(arr)         # 1
np.max(arr)         # 6
np.argmin(arr)      # 0 (index of min)
np.argmax(arr)      # 5 (index of max)
np.cumsum(arr)      # [1, 3, 6, 10, 15, 21]
```

### Broadcasting:
```python
# Broadcasting allows operations on arrays of different shapes
a = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
b = np.array([1, 2, 3])

a + b  # b broadcasts to match a's shape
# [[2, 4, 6], [5, 7, 9], [8, 10, 12]]

# Broadcasting rules:
# 1. If dimensions differ, pad smaller shape with 1s on left
# 2. If dimension size differs and neither is 1, error
# 3. If dimension is 1, broadcast to match larger size
```

### Linear Algebra:
```python
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

np.dot(a, b)           # Matrix multiplication
a @ b                  # Same (Python 3.5+)
np.linalg.inv(a)       # Inverse
np.linalg.det(a)       # Determinant
np.linalg.eig(a)       # Eigenvalues and eigenvectors
np.linalg.solve(a, b)  # Solve linear system AX = B
```

## 3.2 Pandas

### Overview:
Pandas provides DataFrame and Series objects for data manipulation and analysis.

### Series:
```python
import pandas as pd

# One-dimensional labeled array
s = pd.Series([10, 20, 30, 40], index=['a', 'b', 'c', 'd'])

s.values      # array([10, 20, 30, 40])
s.index       # Index(['a', 'b', 'c', 'd'])
s['a']        # 10
s[0]          # 10 (positional)
s['a':'c']    # Series with 'a', 'b', 'c'
s[s > 25]     # Boolean indexing
s.mean()      # 25
```

### DataFrame:
```python
# Two-dimensional labeled data structure
data = {
    'name': ['Ram', 'Sita', 'Hari', 'Gita'],
    'age': [25, 24, 26, 23],
    'city': ['Ktm', 'Pkr', 'Ktm', 'Bkt'],
    'score': [85, 92, 78, 90]
}
df = pd.DataFrame(data)

# Head and tail
df.head(2)     # First 2 rows
df.tail(2)     # Last 2 rows
df.sample(2)   # Random 2 rows

# Information
df.info()      # Column types, non-null counts
df.describe()  # Statistical summary
df.shape       # (4, 4)
df.columns     # Index(['name', 'age', 'city', 'score'])
df.dtypes      # Data types of each column

# Column access
df['name']         # Series
df.age             # Series (dot notation)
df[['name', 'age']]  # DataFrame (subset)
```

### Indexing and Selection:
```python
# loc - Label-based indexing
df.loc[0]                # First row (by index label)
df.loc[0:2, 'name']      # Rows 0-2, name column
df.loc[df['score'] > 85] # Boolean indexing
df.loc[:, 'name':'city'] # Columns name through city

# iloc - Integer position indexing
df.iloc[0]               # First row
df.iloc[0:3, 0:2]        # First 3 rows, first 2 columns
df.iloc[[0, 2], [0, 3]]  # Rows 0,2 and columns 0,3

# Setting values
df.loc[0, 'score'] = 88
df.loc[df['score'] > 90, 'grade'] = 'A'
```

### Data Cleaning:
```python
# Handling missing values
df.isnull()               # Boolean mask of NaN
df.isnull().sum()         # Count of NaN per column
df.dropna()               # Drop rows with any NaN
df.dropna(axis=1)         # Drop columns with any NaN
df.dropna(subset=['age']) # Drop NaN in specific columns
df.fillna(0)              # Fill NaN with 0
df.fillna(df.mean())      # Fill with column mean
df.fillna(method='ffill') # Forward fill
df.fillna(method='bfill') # Backward fill

# Handling duplicates
df.duplicated()           # Boolean mask of duplicates
df.duplicated(subset=['name'])  # Check duplicates in column
df.drop_duplicates()      # Remove duplicate rows

# Outlier detection
q1 = df['score'].quantile(0.25)
q3 = df['score'].quantile(0.75)
iqr = q3 - q1
lower = q1 - 1.5*iqr
upper = q3 + 1.5*iqr
outliers = df[(df['score'] < lower) | (df['score'] > upper)]
```

### Data Transformation:
```python
# Adding/removing columns
df['total'] = df['score'] * 2
df['bonus'] = df['score'].apply(lambda x: 5 if x > 85 else 0)
df.drop('temp_col', axis=1, inplace=True)

# Renaming
df.rename(columns={'score': 'marks'}, inplace=True)

# Mapping
df['gender'] = df['name'].map({'Ram': 'M', 'Sita': 'F', 'Hari': 'M', 'Gita': 'F'})

# Applying functions
df['score_squared'] = df['score'].apply(lambda x: x**2)
df['score_category'] = df['score'].apply(
    lambda x: 'High' if x > 85 else 'Medium' if x > 70 else 'Low'
)

# Categorical data
df['city'] = df['city'].astype('category')

# Sorting
df.sort_values('score', ascending=False)
df.sort_values(['city', 'score'], ascending=[True, False])

# String operations (vectorized)
df['name_upper'] = df['name'].str.upper()
df['name_len'] = df['name'].str.len()
df['has_a'] = df['name'].str.contains('a', case=False)
```

### GroupBy Operations:
```python
# Group data and apply aggregation
df_grouped = df.groupby('city')

# Aggregation
df_grouped['score'].mean()         # Mean score per city
df_grouped['score'].agg(['mean', 'sum', 'count', 'std'])
df_grouped.agg({
    'score': 'mean',
    'age': 'median',
    'name': 'count'
})

# Multiple aggregations per column
df.groupby('city')['score'].agg(
    avg_score='mean',
    max_score='max',
    count='count'
)

# Transformation
df['score_normalized'] = df.groupby('city')['score'].transform(
    lambda x: (x - x.mean()) / x.std()
)

# Filtering
df.filtered = df.groupby('city').filter(lambda x: x['score'].mean() > 80)

# Apply custom function
df.groupby('city').apply(lambda x: x.describe())
```

### Merging and Joining:
```python
# Concatenation
pd.concat([df1, df2])            # Row-wise
pd.concat([df1, df2], axis=1)    # Column-wise

# Merging (SQL-like joins)
merged = pd.merge(
    left=df_employees,
    right=df_departments,
    left_on='dept_id',
    right_on='id',
    how='inner'  # inner, left, right, outer
)

# Joining on index
joined = df1.join(df2, how='left')

# Example
orders = pd.DataFrame({
    'order_id': [1, 2, 3],
    'customer_id': [101, 102, 101],
    'amount': [2500, 1800, 3000]
})
customers = pd.DataFrame({
    'customer_id': [101, 102],
    'name': ['Ram', 'Sita'],
    'city': ['Ktm', 'Pkr']
})

result = pd.merge(orders, customers, on='customer_id')
#    order_id  customer_id  amount name city
# 0         1          101    2500  Ram  Ktm
# 1         3          101    3000  Ram  Ktm
# 2         2          102    1800 Sita  Pkr
```

### Time Series:
```python
# Creating date ranges
dates = pd.date_range('2024-01-01', periods=10, freq='D')

# DataFrame with datetime index
ts_data = pd.DataFrame({
    'value': np.random.randn(10)
}, index=dates)

# Resampling
ts_data.resample('W').mean()   # Weekly average
ts_data.resample('M').sum()    # Monthly sum

# Date operations
df['date'] = pd.to_datetime(df['date_column'])
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
df['day'] = df['date'].dt.day
df['dayofweek'] = df['date'].dt.dayofweek  # Monday=0
df['quarter'] = df['date'].dt.quarter

# Shifting and differencing
ts_data.shift(1)          # Previous period's value
ts_data.diff()            # Period-over-period change
ts_data.pct_change()      # Percentage change
```

### Pivot Tables:
```python
# Similar to Excel pivot tables
pivot = pd.pivot_table(
    df,
    values='score',
    index='city',
    columns='grade',
    aggfunc='mean',
    fill_value=0
)

# Cross-tabulation
ct = pd.crosstab(df['city'], df['grade'])

# Melt (unpivot)
melted = pd.melt(df, id_vars=['name'], value_vars=['age', 'score'])
```

## 3.3 Matplotlib

### Overview:
Comprehensive library for creating static, animated, and interactive visualizations.

### Basic Plotting:
```python
import matplotlib.pyplot as plt
import numpy as np

# Line plot
x = np.linspace(0, 10, 100)
y = np.sin(x)

plt.figure(figsize=(8, 5))
plt.plot(x, y, label='sin(x)', color='blue', linewidth=2)
plt.plot(x, np.cos(x), label='cos(x)', color='red', linestyle='--')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Sine and Cosine Waves')
plt.legend()
plt.grid(True)
plt.show()

# Scatter plot
x = np.random.randn(100)
y = np.random.randn(100)
colors = np.random.rand(100)
sizes = np.random.rand(100) * 100

plt.scatter(x, y, c=colors, s=sizes, alpha=0.5)
plt.colorbar()
plt.show()
```

### Bar Charts:
```python
# Vertical bar chart
categories = ['A', 'B', 'C', 'D']
values = [23, 45, 56, 78]
plt.bar(categories, values, color=['red', 'blue', 'green', 'orange'])
plt.title('Bar Chart Example')
plt.xlabel('Categories')
plt.ylabel('Values')
plt.show()

# Horizontal bar chart
plt.barh(categories, values)
plt.show()

# Grouped bar chart
x = np.arange(4)
width = 0.35
plt.bar(x - width/2, values1, width, label='Group 1')
plt.bar(x + width/2, values2, width, label='Group 2')
plt.xticks(x, categories)
plt.legend()
plt.show()
```

### Histograms:
```python
data = np.random.randn(1000)
plt.hist(data, bins=30, alpha=0.7, edgecolor='black')
plt.title('Histogram')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.show()

# Multiple histograms
plt.hist(data1, bins=30, alpha=0.5, label='Dataset 1')
plt.hist(data2, bins=30, alpha=0.5, label='Dataset 2')
plt.legend()
plt.show()
```

### Box Plots:
```python
data = [np.random.randn(100) for _ in range(4)]
plt.boxplot(data, labels=['A', 'B', 'C', 'D'])
plt.title('Box Plot')
plt.show()
```

### Pie Charts:
```python
sizes = [30, 25, 20, 15, 10]
labels = ['Category A', 'Category B', 'Category C', 'Category D', 'Other']
colors = ['gold', 'lightcoral', 'lightskyblue', 'lightgreen', 'lightgrey']
explode = (0.1, 0, 0, 0, 0)  # Explode first slice

plt.pie(sizes, explode=explode, labels=labels, colors=colors,
        autopct='%1.1f%%', shadow=True, startangle=140)
plt.axis('equal')  # Equal aspect ratio
plt.show()
```

### Subplots:
```python
fig, axes = plt.subplots(2, 2, figsize=(10, 8))

axes[0, 0].plot(x, y)
axes[0, 0].set_title('Plot 1')

axes[0, 1].scatter(x, y)
axes[0, 1].set_title('Scatter')

axes[1, 0].hist(data, bins=30)
axes[1, 0].set_title('Histogram')

axes[1, 1].boxplot(data_list)
axes[1, 1].set_title('Box Plot')

plt.tight_layout()
plt.show()
```

### Styling and Customization:
```python
# Available styles
print(plt.style.available)

# Use a style
plt.style.use('seaborn-v0_8-darkgrid')
plt.style.use('ggplot')
plt.style.use('fivethirtyeight')

# Customizing
fig, ax = plt.subplots()
ax.plot(x, y, color='#ff5733', marker='o', linestyle='-', linewidth=2, markersize=4)
ax.set_xlabel('X Label', fontsize=12, fontweight='bold')
ax.set_ylabel('Y Label', fontsize=12, fontweight='bold')
ax.set_title('Customized Plot', fontsize=14, fontweight='bold')
ax.legend(['Data'], loc='upper right')
ax.grid(True, alpha=0.3)
ax.set_xlim(0, 10)
ax.set_ylim(-1.5, 1.5)
ax.tick_params(axis='both', labelsize=10)
```

### Saving Figures:
```python
plt.savefig('plot.png', dpi=300, bbox_inches='tight')
plt.savefig('plot.pdf', format='pdf')
plt.savefig('plot.svg', format='svg')
```

---

# Unit 4: Data Processing (13 Hrs)

## 4.1 Data Loading

### Reading Data from Files:
```python
import pandas as pd

# CSV
df = pd.read_csv('data.csv')
df = pd.read_csv('data.csv', encoding='utf-8')
df = pd.read_csv('data.csv', sep=';')  # Custom delimiter

# Excel
df = pd.read_excel('data.xlsx', sheet_name='Sheet1')
df = pd.read_excel('data.xlsx', sheet_name=[0, 1])  # Multiple sheets

# JSON
df = pd.read_json('data.json')

# SQL
import sqlite3
conn = sqlite3.connect('database.db')
df = pd.read_sql("SELECT * FROM employees", conn)

# HTML tables
tables = pd.read_html('page.html')
df = tables[0]

# Parquet, Feather (efficient formats)
df = pd.read_parquet('data.parquet')
df = pd.read_feather('data.feather')

# Clipboard
df = pd.read_clipboard()

# Parameters
df = pd.read_csv('data.csv',
    header=0,                     # Row to use as column names
    names=['a', 'b', 'c'],        # Custom column names
    index_col='id',              # Column to use as index
    usecols=['name', 'age'],     # Columns to load
    dtype={'age': float},         # Data types
    parse_dates=['date'],         # Parse date columns
    nrows=1000,                   # Number of rows to read
    skiprows=10,                  # Rows to skip
    na_values=['NA', 'N/A', '']  # Values to treat as NaN
)
```

### Writing Data:
```python
df.to_csv('output.csv', index=False)
df.to_excel('output.xlsx', sheet_name='Sheet1', index=False)
df.to_json('output.json', orient='records')
df.to_sql('table_name', conn, if_exists='replace')
df.to_parquet('output.parquet')
df.to_feather('output.feather')
```

## 4.2 Data Wrangling

### Overview:
Data wrangling is the process of cleaning, transforming, and mapping raw data into a format suitable for analysis.

### Filtering:
```python
# Boolean indexing
filtered = df[df['age'] > 25]
filtered = df[(df['age'] > 25) & (df['city'] == 'Ktm')]
filtered = df[(df['age'] > 25) | (df['score'] > 90)]

# isin
filtered = df[df['city'].isin(['Ktm', 'Pkr'])]

# between
filtered = df[df['age'].between(20, 30)]

# Query method (string-based)
filtered = df.query('age > 25 and city == "Ktm"')
filtered = df.query('score > @threshold')  # Using variable
```

### Handling Missing Data:
```python
# Detection
df.isna().sum()           # Count missing per column
df.isna().any(axis=1)     # Rows with any missing

# Removal
df.dropna(thresh=3)       # Keep rows with at least 3 non-NA values
df.dropna(subset=['age']) # Drop if specific column is NA

# Imputation
df['age'].fillna(df['age'].median(), inplace=True)
df['city'].fillna(df['city'].mode()[0], inplace=True)

# Interpolation
df['value'].interpolate(method='linear')  # Linear interpolation

# Forward/backward fill
df.fillna(method='ffill', limit=2)   # Forward fill max 2
df.fillna(method='bfill')
```

### Data Type Conversion:
```python
# Check types
df.dtypes

# Convert types
df['age'] = df['age'].astype(float)
df['date'] = pd.to_datetime(df['date'])
df['score'] = pd.to_numeric(df['score'], errors='coerce')
df['category'] = df['code'].astype('category')

# Create categorical
df['score_group'] = pd.cut(df['score'], 
    bins=[0, 40, 60, 80, 100],
    labels=['Fail', 'Pass', 'Good', 'Excellent'])

# Custom categories
df['segment'] = pd.qcut(df['amount'], 4, labels=['Low', 'Medium', 'High', 'Premium'])
```

### String Operations:
```python
# Vectorized string operations
df['name'].str.lower()
df['name'].str.replace(' ', '_')
df['name'].str.split(' ', expand=True)  # Split into columns
df['code'].str.extract(r'(\d+)')        # Extract pattern
df['code'].str.contains('NP')           # Check pattern
df['phone'].str.strip()                 # Remove whitespace

# Cleaning example
def clean_text(text):
    text = str(text).lower().strip()
    text = re.sub(r'[^\w\s]', '', text)  # Remove punctuation
    text = re.sub(r'\s+', ' ', text)     # Normalize spaces
    return text

df['clean_name'] = df['name'].apply(clean_text)
```

### Handling Outliers:
```python
# Z-score method
from scipy import stats
z_scores = np.abs(stats.zscore(df['score']))
df_no_outliers = df[z_scores < 3]

# IQR method
Q1 = df['score'].quantile(0.25)
Q3 = df['score'].quantile(0.75)
IQR = Q3 - Q1
df_no_outliers = df[
    ~((df['score'] < (Q1 - 1.5 * IQR)) | 
      (df['score'] > (Q3 + 1.5 * IQR)))
]

# Winsorizing (capping instead of removing)
from scipy.stats.mstats import winsorize
df['score_winsorized'] = winsorize(df['score'], limits=[0.05, 0.05])
```

### Feature Engineering:
```python
# New columns from existing
df['age_group'] = pd.cut(df['age'], bins=[0, 18, 30, 45, 60, 100], 
                         labels=['Youth', 'Young Adult', 'Adult', 'Middle-aged', 'Senior'])
df['name_length'] = df['name'].str.len()
df['name_has_vowel'] = df['name'].str.contains('[aeiou]', case=False)

# Date features
df['date'] = pd.to_datetime(df['date'])
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
df['day'] = df['date'].dt.day
df['day_of_week'] = df['date'].dt.dayofweek
df['is_weekend'] = df['day_of_week'].isin([5, 6])
df['quarter'] = df['date'].dt.quarter
df['elapsed_days'] = (df['date'] - pd.Timestamp('2024-01-01')).dt.days

# Interaction features
df['age_score'] = df['age'] * df['score']
df['age_sq'] = df['age'] ** 2
df['log_score'] = np.log1p(df['score'])  # log(1+x)
```

### Data Validation:
```python
# Check constraints
assert df['age'].between(0, 120).all(), "Age out of range"
assert df['email'].str.contains('@').all(), "Invalid email"
assert df['score'].notna().all(), "Missing scores"

# Detect anomalies
anomalies = df[
    (df['age'] < 0) | (df['age'] > 120) |
    (df['score'] < 0) | (df['score'] > 100)
]
```

## 4.3 Aggregation

### Summary Statistics:
```python
# Basic
df['score'].mean()
df.median()
df.std()
df.var()
df.min()
df.max()
df.quantile([0.25, 0.5, 0.75])
df.skew()       # Skewness
df.kurtosis()   # Kurtosis

# Describe
df.describe()                     # Numeric columns only
df.describe(include='all')        # All columns
df.describe(include=['object'])   # Object columns only

# Value counts
df['city'].value_counts()
df['city'].value_counts(normalize=True)  # Percentages
df['city'].value_counts().plot(kind='bar')

# Correlation
df[['age', 'score', 'income']].corr()
#            age     score    income
# age      1.000    -0.123    0.456
# score   -0.123    1.000    0.789
# income   0.456    0.789    1.000

# Covariance
df[['age', 'score']].cov()

# Mode
df['city'].mode()
```

### GroupBy Aggregation:
```python
# Group by single column
df.groupby('city')['score'].mean()

# Group by multiple columns
df.groupby(['city', 'grade'])['score'].mean()

# Multiple aggregation functions
df.groupby('city')['score'].agg(['mean', 'median', 'std', 'count'])

# Named aggregation (Pandas 0.25+)
df.groupby('city').agg(
    avg_score=('score', 'mean'),
    max_score=('score', 'max'),
    count=('name', 'count'),
    avg_age=('age', 'mean')
)

# Multiple columns, multiple aggregations
df.groupby('city').agg({
    'score': ['mean', 'median', 'max'],
    'age': ['mean', 'std'],
    'name': 'count'
})

# Custom aggregation
def range_func(x):
    return x.max() - x.min()

df.groupby('city')['score'].agg(['mean', range_func])
```

### Window Functions:
```python
# Rolling window
df['rolling_mean'] = df['score'].rolling(window=3).mean()
df['rolling_std'] = df['score'].rolling(window=3).std()
df['expanding_mean'] = df['score'].expanding().mean()  # Cumulative

# Rank
df['rank'] = df['score'].rank(ascending=False)
df['dense_rank'] = df['score'].rank(method='dense')
df['percent_rank'] = df['score'].rank(pct=True)

# Shift and difference
df['prev_score'] = df.groupby('city')['score'].shift(1)
df['score_change'] = df['score'] - df.groupby('city')['score'].shift(1)
```

## 4.4 GroupBy Deep Dive

### The Split-Apply-Combine Pattern:
```
┌─────────────────────────────────────────────────────────────┐
│              SPLIT-APPLY-COMBINE                             │
│                                                              │
│                   DataFrame                                  │
│                      │                                       │
│                   Split                                       │
│                      │                                       │
│         ┌────────┬───┴───┬────────┐                         │
│         │        │       │        │                         │
│       Group 1  Group 2  Group 3  Group N                    │
│         │        │       │        │                         │
│       Apply    Apply   Apply    Apply                       │
│         │        │       │        │                         │
│       Result 1 Result 2 Result 3 Result N                   │
│         │        │       │        │                         │
│         └────────┴───┬───┴────────┘                         │
│                      │                                       │
│                   Combine                                    │
│                      │                                       │
│               Final Result                                   │
└─────────────────────────────────────────────────────────────┘
```

### Advanced GroupBy:
```python
# Multiple group keys
grouped = df.groupby(['city', 'grade'])

# Iterate through groups
for (city, grade), group_df in grouped:
    print(f"City: {city}, Grade: {grade}")
    print(group_df.head())

# Get a specific group
grouped.get_group(('Ktm', 'A'))

# Transformation
z_scores = df.groupby('city')['score'].transform(
    lambda x: (x - x.mean()) / x.std()
)

# Filter groups
filtered = df.groupby('city').filter(lambda x: len(x) >= 10)

# Apply multiple functions
result = df.groupby('city')['score'].pipe(
    lambda x: x.agg(['mean', 'std', 'count'])
)

# Hierarchical index operations
df.groupby(['city', 'grade']).mean().xs('Ktm', level='city')
```

### Practical Data Processing Pipeline:
```python
def process_sales_data(filepath):
    """Complete data processing pipeline."""
    
    # 1. Load data
    df = pd.read_csv(filepath)
    
    # 2. Initial cleaning
    df = df.dropna(subset=['amount', 'date'])
    df = df.drop_duplicates()
    
    # 3. Type conversions
    df['date'] = pd.to_datetime(df['date'])
    df['amount'] = pd.to_numeric(df['amount'], errors='coerce')
    
    # 4. Feature engineering
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    df['quarter'] = df['date'].dt.quarter
    df['day_of_week'] = df['date'].dt.dayofweek
    df['is_weekend'] = df['day_of_week'].isin([5, 6])
    
    # 5. Handle outliers
    Q1 = df['amount'].quantile(0.25)
    Q3 = df['amount'].quantile(0.75)
    IQR = Q3 - Q1
    df = df[
        (df['amount'] >= Q1 - 1.5*IQR) & 
        (df['amount'] <= Q3 + 1.5*IQR)
    ]
    
    # 6. Aggregation
    monthly_sales = df.groupby(['year', 'month']).agg(
        total_sales=('amount', 'sum'),
        avg_sale=('amount', 'mean'),
        num_orders=('order_id', 'count'),
        unique_customers=('customer_id', 'nunique')
    ).reset_index()
    
    # 7. Customer analysis
    customer_stats = df.groupby('customer_id').agg(
        total_spent=('amount', 'sum'),
        avg_order_value=('amount', 'mean'),
        num_orders=('order_id', 'nunique'),
        first_purchase=('date', 'min'),
        last_purchase=('date', 'max')
    ).reset_index()
    
    customer_stats['recency'] = (
        df['date'].max() - customer_stats['last_purchase']
    ).dt.days
    customer_stats['frequency'] = customer_stats['num_orders']
    customer_stats['monetary'] = customer_stats['total_spent']
    
    # 8. Segment customers
    customer_stats['segment'] = pd.qcut(
        customer_stats['total_spent'],
        q=4,
        labels=['Bronze', 'Silver', 'Gold', 'Platinum']
    )
    
    return {
        'monthly_sales': monthly_sales,
        'customer_stats': customer_stats,
        'clean_data': df
    }
```

---

# Important for TU Exams

## Short Answer Questions (5 marks each)

### Q1. Explain the difference between lists and tuples in Python.

| Aspect | List | Tuple |
|--------|------|-------|
| **Mutability** | Mutable (can be modified) | Immutable (cannot be modified) |
| **Syntax** | `[1, 2, 3]` | `(1, 2, 3)` |
| **Performance** | Slower | Faster |
| **Memory** | More overhead | Less overhead |
| **Hashable** | No (cannot be dict key) | Yes (can be dict key) |
| **Use cases** | Dynamic collections | Fixed data, dict keys |

### Q2. What are *args and **kwargs in Python functions?

`*args` captures variable number of positional arguments as a tuple:
```python
def sum_all(*args):
    return sum(args)

sum_all(1, 2, 3, 4)  # 10
```

`**kwargs` captures variable number of keyword arguments as a dict:
```python
def print_info(**kwargs):
    for k, v in kwargs.items():
        print(f"{k}: {v}")

print_info(name="Ram", age=25, city="Ktm")
```

### Q3. Explain the difference between `__str__` and `__repr__`.

- `__repr__`: Official string representation (for debugging). Should be unambiguous. Falls back to `__repr__` if `__str__` is missing.
- `__str__`: Informal/readable representation (for end users). Falls back to `__repr__` if missing.

```python
class Person:
    def __repr__(self):
        return f"Person('{self.name}', {self.age})"
    def __str__(self):
        return f"{self.name}, {self.age} years old"
```

### Q4. How do you handle exceptions in Python?

```python
try:
    # Code that might raise exception
    result = risky_operation()
except ValueError as e:
    # Handle specific exception
    print(f"Value error: {e}")
except (TypeError, ZeroDivisionError):
    # Handle multiple exception types
    print("Type or division error")
except Exception as e:
    # Catch-all for unexpected errors
    print(f"Unexpected error: {e}")
else:
    # Executes if no exception occurred
    print("Operation successful")
finally:
    # Always executes (cleanup)
    cleanup_resources()
```

### Q5. What is the difference between `loc` and `iloc` in Pandas?

- **`loc`**: Label-based indexing. Uses index labels and column names.
  ```python
  df.loc[0:5, 'name':'score']  # Rows with labels 0-5, columns name through score
  ```
- **`iloc`**: Integer position-based indexing. Uses 0-based positions.
  ```python
  df.iloc[0:5, 0:3]  # First 5 rows, first 3 columns
  ```

### Q6. Explain list comprehension with examples.

List comprehension provides a concise way to create lists:
```python
# Basic syntax: [expression for item in iterable if condition]

# Squares of 0-9
squares = [x**2 for x in range(10)]

# Even numbers only
evens = [x for x in range(20) if x % 2 == 0]

# Nested loop
matrix = [[i+j for j in range(3)] for i in range(3)]

# With if-else
result = ["even" if x % 2 == 0 else "odd" for x in range(10)]
```

### Q7. What is Method Resolution Order (MRO) in Python inheritance?

MRO determines the order in which base classes are searched when looking for a method. Python uses C3 linearization algorithm.

```python
class A: pass
class B(A): pass
class C(A): pass
class D(B, C): pass

print(D.__mro__)
# D -> B -> C -> A -> object
```

MRO follows the rule: children before parents, and respects the order in class definition.

### Q8. Explain the difference between NumPy arrays and Python lists.

| Aspect | NumPy Array | Python List |
|--------|-------------|-------------|
| **Data type** | Homogeneous (same type) | Heterogeneous (mixed types) |
| **Performance** | Fast (C implementation) | Slower (Python objects) |
| **Memory** | Compact (contiguous) | Larger (object pointers) |
| **Operations** | Vectorized operations | Loops required |
| **Broadcasting** | Supported | Not supported |
| **Functionality** | Linear algebra, ufuncs | Flexible, general purpose |

### Q9. What are the key differences between `merge()` and `concat()` in Pandas?

- **`concat()`**: Stacks DataFrames vertically (default) or horizontally. No key-based matching.
  ```python
  pd.concat([df1, df2])             # Row-wise
  pd.concat([df1, df2], axis=1)     # Column-wise
  ```
- **`merge()`**: Combines DataFrames on common columns/indices (SQL-like joins).
  ```python
  pd.merge(df1, df2, on='key', how='inner')
  ```

### Q10. How do you read and write CSV files using Pandas?

```python
# Reading
df = pd.read_csv('file.csv', 
    header=0,                    # Row is header
    index_col='id',             # Use 'id' as index
    usecols=['col1', 'col2'],   # Load specific columns
    dtype={'col1': int},        # Specify types
    parse_dates=['date'],       # Parse dates
    na_values=['NA', '']        # Treat as NaN
)

# Writing
df.to_csv('output.csv', 
    index=False,               # Don't write index
    encoding='utf-8',          # Encoding
    sep=',',                   # Delimiter
    columns=['col1', 'col2']   # Specific columns
)
```

## Long Answer Questions (10 marks each)

### Q11. Write a complete Python program implementing class hierarchy for a university management system.

```python
class Person:
    """Base class for all persons in the university."""
    
    def __init__(self, name, address, phone, email):
        self.name = name
        self.address = address
        self.phone = phone
        self.email = email
        self._id = None  # Protected attribute
    
    def display_info(self):
        return f"{self.name} | {self.email}"
    
    def update_contact(self, phone=None, email=None):
        if phone: self.phone = phone
        if email: self.email = email


class Student(Person):
    """Student inherits from Person."""
    
    def __init__(self, name, address, phone, email, student_id, major):
        super().__init__(name, address, phone, email)
        self.student_id = student_id
        self.major = major
        self.__courses = {}  # Private: {course_code: grade}
        self._gpa = 0.0
    
    def enroll_course(self, course_code):
        if course_code not in self.__courses:
            self.__courses[course_code] = None
            return True
        return False
    
    def assign_grade(self, course_code, grade):
        if course_code in self.__courses:
            grade_points = {'A': 4.0, 'B': 3.0, 'C': 2.0, 'D': 1.0, 'F': 0.0}
            if grade in grade_points:
                self.__courses[course_code] = grade
                self._calculate_gpa()
                return True
        return False
    
    def _calculate_gpa(self):
        grade_points = {'A': 4.0, 'B': 3.0, 'C': 2.0, 'D': 1.0, 'F': 0.0}
        grades = [g for g in self.__courses.values() if g]
        if grades:
            self._gpa = sum(grade_points[g] for g in grades) / len(grades)
    
    def get_gpa(self):
        return self._gpa
    
    def display_info(self):
        return (f"Student: {self.name} (ID: {self.student_id})\n"
                f"Major: {self.major} | GPA: {self._gpa:.2f}\n"
                f"Courses: {', '.join(self.__courses.keys())}")


class Professor(Person):
    """Professor inherits from Person."""
    
    def __init__(self, name, address, phone, email, emp_id, department):
        super().__init__(name, address, phone, email)
        self.emp_id = emp_id
        self.department = department
        self.__courses_teaching = []
        self.salary = 0
    
    def assign_course(self, course):
        if course not in self.__courses_teaching:
            self.__courses_teaching.append(course)
            return True
        return False
    
    def set_salary(self, amount):
        if amount > 0:
            self.salary = amount
    
    def display_info(self):
        return (f"Professor: {self.name} (ID: {self.emp_id})\n"
                f"Department: {self.department}\n"
                f"Teaching: {', '.join(self.__courses_teaching)}")


class Course:
    """Separate class for course management."""
    
    def __init__(self, code, name, credits, professor=None):
        self.code = code
        self.name = name
        self.credits = credits
        self.professor = professor
        self.__students = []
    
    def add_student(self, student):
        if student not in self.__students:
            self.__students.append(student)
            return True
        return False
    
    def get_student_count(self):
        return len(self.__students)
    
    def display_info(self):
        prof_name = self.professor.name if self.professor else "TBA"
        return (f"Course: {self.code} - {self.name}\n"
                f"Credits: {self.credits} | Professor: {prof_name}\n"
                f"Enrolled: {len(self.__students)} students")


class University:
    """Manages the entire university system."""
    
    def __init__(self, name):
        self.name = name
        self.students = {}
        self.professors = {}
        self.courses = {}
    
    def add_student(self, student):
        self.students[student.student_id] = student
    
    def add_professor(self, professor):
        self.professors[professor.emp_id] = professor
    
    def add_course(self, course):
        self.courses[course.code] = course
    
    def enroll_student(self, student_id, course_code):
        if student_id in self.students and course_code in self.courses:
            student = self.students[student_id]
            course = self.courses[course_code]
            if student.enroll_course(course_code):
                course.add_student(student)
                return True
        return False
    
    def get_student_report(self, student_id):
        if student_id in self.students:
            return self.students[student_id].display_info()
        return "Student not found"
    
    def display_summary(self):
        return (f"University: {self.name}\n"
                f"Students: {len(self.students)}\n"
                f"Professors: {len(self.professors)}\n"
                f"Courses: {len(self.courses)}")


# Usage example
if __name__ == "__main__":
    tu = University("Tribhuvan University")
    
    # Create entities
    ram = Student("Ram Sharma", "Ktm", "12345", "ram@tu.edu", "S001", "CS")
    sita = Professor("Dr. Sita Adhikari", "Pkr", "67890", "sita@tu.edu", "P001", "CS")
    python_course = Course("CS501", "Advanced Python", 3, sita)
    
    # Add to university
    tu.add_student(ram)
    tu.add_professor(sita)
    tu.add_course(python_course)
    
    # Enroll
    tu.enroll_student("S001", "CS501")
    ram.assign_grade("CS501", "A")
    
    # Reports
    print(tu.display_summary())
    print()
    print(tu.get_student_report("S001"))
    print()
    print(python_course.display_info())
```

### Q12. Write a Python program using Pandas to analyze a sales dataset including data loading, cleaning, aggregation, and visualization.

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Create sample sales data
np.random.seed(42)
dates = pd.date_range('2024-01-01', '2024-12-31', freq='H')
n = len(dates)

sales_data = {
    'date': np.random.choice(dates, 10000),
    'product': np.random.choice(['Laptop', 'Phone', 'Tablet', 'Watch', 'Headphones'], 10000),
    'category': np.random.choice(['Electronics', 'Accessories'], 10000),
    'quantity': np.random.randint(1, 10, 10000),
    'price': np.random.choice([50000, 35000, 25000, 15000, 5000], 10000),
    'customer_id': np.random.randint(1000, 1100, 10000),
    'region': np.random.choice(['Ktm', 'Pkr', 'Bkt', 'Ltp', 'Bhr'], 10000)
}

df = pd.DataFrame(sales_data)

# 2. Feature engineering
df['total_amount'] = df['quantity'] * df['price']
df['date'] = pd.to_datetime(df['date'])
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
df['day'] = df['date'].dt.day
df['day_of_week'] = df['date'].dt.dayofweek
df['hour'] = df['date'].dt.hour
df['is_weekend'] = df['day_of_week'].isin([5, 6])

# 3. Introduce some missing values for cleaning demo
df.loc[df.sample(frac=0.05).index, 'quantity'] = np.nan

# 4. Data cleaning
print("Missing values before cleaning:")
print(df.isnull().sum())

df['quantity'].fillna(df['quantity'].median(), inplace=True)
df['total_amount'] = df['quantity'] * df['price']

print("\nMissing values after cleaning:")
print(df.isnull().sum())

# 5. Remove duplicates
df.drop_duplicates(inplace=True)

# 6. Handle outliers
Q1 = df['total_amount'].quantile(0.25)
Q3 = df['total_amount'].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR
outliers_removed = len(df[(df['total_amount'] < lower) | (df['total_amount'] > upper)])
df = df[(df['total_amount'] >= lower) & (df['total_amount'] <= upper)]
print(f"\nRemoved {outliers_removed} outlier transactions")

# 7. Aggregation: Monthly sales by product
monthly_sales = df.groupby(['year', 'month', 'product']).agg(
    total_revenue=('total_amount', 'sum'),
    total_quantity=('quantity', 'sum'),
    num_transactions=('total_amount', 'count'),
    avg_transaction=('total_amount', 'mean')
).reset_index()

print("\nMonthly sales sample:")
print(monthly_sales.head(10))

# 8. Top products by revenue
top_products = df.groupby('product')['total_amount'].sum().sort_values(ascending=False)
print(f"\nTop products by revenue:\n{top_products}")

# 9. Regional analysis
regional = df.groupby('region').agg(
    revenue=('total_amount', 'sum'),
    customers=('customer_id', 'nunique'),
    transactions=('total_amount', 'count')
).sort_values('revenue', ascending=False)
print(f"\nRegional analysis:\n{regional}")

# 10. Customer analysis
customer_stats = df.groupby('customer_id').agg(
    total_spent=('total_amount', 'sum'),
    avg_order=('total_amount', 'mean'),
    num_orders=('total_amount', 'count'),
    first_purchase=('date', 'min'),
    last_purchase=('date', 'max')
).reset_index()

customer_stats['recency'] = (df['date'].max() - customer_stats['last_purchase']).dt.days
customer_stats['segment'] = pd.qcut(
    customer_stats['total_spent'], q=4, 
    labels=['Bronze', 'Silver', 'Gold', 'Platinum']
)

# 11. Visualization
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Monthly revenue trend
monthly_revenue = df.groupby(df['date'].dt.to_period('M'))['total_amount'].sum()
axes[0, 0].plot(monthly_revenue.index.astype(str), monthly_revenue.values, marker='o')
axes[0, 0].set_title('Monthly Revenue Trend')
axes[0, 0].tick_params(axis='x', rotation=45)

# Revenue by product
top_products.plot(kind='bar', ax=axes[0, 1], color='coral')
axes[0, 1].set_title('Revenue by Product')
axes[0, 1].set_ylabel('Revenue (NPR)')

# Sales by region
regional['revenue'].plot(kind='pie', ax=axes[1, 0], autopct='%1.1f%%')
axes[1, 0].set_title('Revenue Distribution by Region')

# Customer segments
customer_stats['segment'].value_counts().plot(kind='bar', ax=axes[1, 1], color='green')
axes[1, 1].set_title('Customer Segments')
axes[1, 1].set_ylabel('Number of Customers')

plt.tight_layout()
plt.show()

# 12. Export summary
summary = {
    'total_revenue': df['total_amount'].sum(),
    'total_transactions': len(df),
    'avg_order_value': df['total_amount'].mean(),
    'unique_customers': df['customer_id'].nunique(),
    'total_products_sold': df['quantity'].sum()
}
print(f"\n=== SALES SUMMARY ===")
for k, v in summary.items():
    print(f"{k}: {v:,.2f}" if isinstance(v, float) else f"{k}: {v:,}")
```

### Q13. Explain all Pandas GroupBy operations with examples.

**The Split-Apply-Combine Strategy:**

**Split:** The data is split into groups based on a key.

**Apply:** A function is applied to each group independently.

**Combine:** The results are combined into a data structure.

**1. Basic GroupBy:**
```python
df.groupby('city')['score'].mean()  # Single aggregation on single column
```

**2. Multiple Aggregations:**
```python
df.groupby('city').agg({
    'score': ['mean', 'max', 'min'],
    'age': 'median'
})
```

**3. Named Aggregations:**
```python
df.groupby('city').agg(
    avg_score=('score', 'mean'),
    max_score=('score', 'max')
)
```

**4. Transformation:**
Returns result with the same shape as the original DataFrame.
```python
df['score_z'] = df.groupby('city')['score'].transform(
    lambda x: (x - x.mean()) / x.std()
)
```

**5. Filtering:**
Keeps groups that satisfy a condition.
```python
df.groupby('city').filter(lambda x: x['score'].mean() > 80)
```

**6. Apply:**
Most flexible, applies function to each group.
```python
df.groupby('city').apply(lambda x: x.describe())
```

**7. Multiple Group Keys:**
```python
df.groupby(['city', 'grade'])['score'].mean()
```

**8. Iterating Over Groups:**
```python
for name, group in df.groupby('city'):
    print(f"City: {name}, Count: {len(group)}")
```

### Q14. Write Python code for NumPy operations including array creation, manipulation, and linear algebra.

```python
import numpy as np

# === ARRAY CREATION ===

# From lists
arr1d = np.array([1, 2, 3, 4, 5])
arr2d = np.array([[1, 2, 3], [4, 5, 6]])

# Special arrays
zeros = np.zeros((3, 4))
ones = np.ones((2, 3))
eye = np.eye(4)
empty = np.empty((3, 3))
full = np.full((2, 2), 7)

# Sequences
arange = np.arange(0, 10, 2)        # [0, 2, 4, 6, 8]
linspace = np.linspace(0, 1, 5)      # [0, 0.25, 0.5, 0.75, 1.0]

# Random
rand = np.random.random((3, 3))      # Uniform [0,1)
randn = np.random.randn(100)         # Normal distribution
randint = np.random.randint(0, 10, 20)  # Random integers

# === ARRAY MANIPULATION ===

arr = np.array([[1, 2, 3], [4, 5, 6]])

arr.reshape(3, 2)       # Reshape to 3x2
arr.ravel()             # Flatten to 1D
arr.T                   # Transpose

# Indexing and slicing
arr[0, 1]               # Element at row 0, col 1
arr[:, 1]               # All rows, column 1
arr[0:2, 0:2]           # Submatrix
arr[arr > 3]            # Boolean indexing

# Concatenation
np.concatenate([arr, arr])  # Row-wise (axis=0)
np.concatenate([arr, arr], axis=1)  # Column-wise
np.vstack([arr, arr])   # Vertical stack
np.hstack([arr, arr])   # Horizontal stack

# Splitting
np.split(arr, 2)        # Split into 2 parts
np.hsplit(arr, 3)       # Split horizontally into 3

# === BROADCASTING ===
a = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
b = np.array([1, 2, 3])
a + b  # b broadcasts to match a: [2,4,6], [5,7,9], [8,10,12]

# === LINEAR ALGEBRA ===
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

# Matrix operations
A @ B                   # Matrix multiplication (Python 3.5+)
np.dot(A, B)            # Same as A @ B
np.linalg.inv(A)        # Matrix inverse
np.linalg.det(A)        # Determinant
np.linalg.eig(A)        # Eigenvalues and eigenvectors
np.trace(A)             # Trace (sum of diagonal)
np.linalg.matrix_rank(A)  # Rank

# Solving linear systems
# Solve: 3x + y = 9, x + 2y = 8
coeff = np.array([[3, 1], [1, 2]])
const = np.array([9, 8])
solution = np.linalg.solve(coeff, const)  # [2, 3]

# === STATISTICAL OPERATIONS ===
data = np.random.randn(1000)

np.mean(data)           # Mean
np.median(data)         # Median
np.std(data)            # Standard deviation
np.var(data)            # Variance
np.min(data)            # Minimum
np.max(data)            # Maximum
np.percentile(data, 25) # 25th percentile
np.corrcoef(x, y)       # Correlation coefficient

# === UNIVERSAL FUNCTIONS ===
arr = np.array([1, 2, 3, 4, 5])

np.sqrt(arr)            # Square root
np.exp(arr)             # Exponential
np.log(arr)             # Natural log
np.sin(arr)             # Sine
np.cos(arr)             # Cosine
np.abs(arr - 3)         # Absolute value
np.power(arr, 2)        # Square
```

### Q15. Write a complete data processing pipeline using Pandas to load, clean, and analyze a dataset.

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import re

class DataPipeline:
    """A reusable data processing pipeline."""
    
    def __init__(self, filepath):
        self.filepath = filepath
        self.df = None
        self.cleaning_log = []
    
    def load_data(self, file_type='csv', **kwargs):
        """Load data from various file formats."""
        try:
            if file_type == 'csv':
                self.df = pd.read_csv(self.filepath, **kwargs)
            elif file_type == 'excel':
                self.df = pd.read_excel(self.filepath, **kwargs)
            elif file_type == 'json':
                self.df = pd.read_json(self.filepath, **kwargs)
            else:
                raise ValueError(f"Unsupported file type: {file_type}")
            
            self.cleaning_log.append(f"Loaded {len(self.df)} rows, {len(self.df.columns)} columns")
            return self
        except Exception as e:
            print(f"Error loading data: {e}")
            raise
    
    def inspect_data(self):
        """Display initial data information."""
        print("=== DATA INSPECTION ===")
        print(f"Shape: {self.df.shape}")
        print(f"\nColumns: {list(self.df.columns)}")
        print(f"\nDtypes:\n{self.df.dtypes}")
        print(f"\nMissing values:\n{self.df.isnull().sum()}")
        print(f"\nSummary statistics:\n{self.df.describe()}")
        print(f"\nFirst 5 rows:\n{self.df.head()}")
        return self
    
    def clean_missing_values(self, strategy='drop', columns=None, fill_value=None):
        """Handle missing values."""
        original_count = len(self.df)
        
        if strategy == 'drop':
            self.df = self.df.dropna(subset=columns)
        elif strategy == 'fill_mean':
            cols = columns or self.df.select_dtypes(include=[np.number]).columns
            for col in cols:
                self.df[col].fillna(self.df[col].mean(), inplace=True)
        elif strategy == 'fill_median':
            cols = columns or self.df.select_dtypes(include=[np.number]).columns
            for col in cols:
                self.df[col].fillna(self.df[col].median(), inplace=True)
        elif strategy == 'fill_mode':
            cols = columns or self.df.columns
            for col in cols:
                self.df[col].fillna(self.df[col].mode()[0], inplace=True)
        elif strategy == 'fill_value':
            for col in columns or self.df.columns:
                self.df[col].fillna(fill_value, inplace=True)
        elif strategy == 'ffill':
            self.df.fillna(method='ffill', inplace=True)
        elif strategy == 'bfill':
            self.df.fillna(method='bfill', inplace=True)
        else:
            raise ValueError(f"Unknown strategy: {strategy}")
        
        removed = original_count - len(self.df)
        self.cleaning_log.append(f"Missing values: {strategy} (removed {removed} rows)")
        return self
    
    def remove_duplicates(self, subset=None):
        """Remove duplicate rows."""
        before = len(self.df)
        self.df = self.df.drop_duplicates(subset=subset)
        removed = before - len(self.df)
        self.cleaning_log.append(f"Removed {removed} duplicate rows")
        return self
    
    def handle_outliers(self, columns, method='iqr', threshold=1.5):
        """Detect and handle outliers."""
        before = len(self.df)
        
        if method == 'iqr':
            for col in columns:
                Q1 = self.df[col].quantile(0.25)
                Q3 = self.df[col].quantile(0.75)
                IQR = Q3 - Q1
                lower = Q1 - threshold * IQR
                upper = Q3 + threshold * IQR
                self.df = self.df[(self.df[col] >= lower) & (self.df[col] <= upper)]
        
        elif method == 'zscore':
            from scipy import stats
            for col in columns:
                z_scores = np.abs(stats.zscore(self.df[col]))
                self.df = self.df[z_scores < threshold]
        
        elif method == 'percentile':
            for col in columns:
                lower = self.df[col].quantile(0.01)
                upper = self.df[col].quantile(0.99)
                self.df = self.df[(self.df[col] >= lower) & (self.df[col] <= upper)]
        
        removed = before - len(self.df)
        self.cleaning_log.append(f"Outliers: {method} threshold={threshold} (removed {removed} rows)")
        return self
    
    def convert_types(self, conversions):
        """Convert column data types.
        conversions: dict of {col_name: target_type}
        """
        for col, dtype in conversions.items():
            if col in self.df.columns:
                try:
                    if dtype == 'datetime':
                        self.df[col] = pd.to_datetime(self.df[col])
                    elif dtype == 'category':
                        self.df[col] = self.df[col].astype('category')
                    elif dtype == 'numeric':
                        self.df[col] = pd.to_numeric(self.df[col], errors='coerce')
                    else:
                        self.df[col] = self.df[col].astype(dtype)
                    self.cleaning_log.append(f"Converted '{col}' to {dtype}")
                except Exception as e:
                    print(f"Warning: Could not convert '{col}': {e}")
        return self
    
    def clean_text_columns(self, columns):
        """Clean text columns - strip, lowercase, normalize spaces."""
        for col in columns:
            if col in self.df.columns:
                self.df[col] = self.df[col].astype(str).str.strip()
                self.df[col] = self.df[col].str.lower()
                self.df[col] = self.df[col].str.replace(r'\s+', ' ', regex=True)
        self.cleaning_log.append(f"Cleaned text columns: {columns}")
        return self
    
    def engineer_features(self):
        """Create new features from existing data."""
        # Date features
        date_cols = [c for c in self.df.columns if self.df[c].dtype == 'datetime64[ns]']
        for col in date_cols:
            self.df[f'{col}_year'] = self.df[col].dt.year
            self.df[f'{col}_month'] = self.df[col].dt.month
            self.df[f'{col}_day'] = self.df[col].dt.day
            self.df[f'{col}_dow'] = self.df[col].dt.dayofweek
            self.df[f'{col}_quarter'] = self.df[col].dt.quarter
        
        # Numeric features
        num_cols = self.df.select_dtypes(include=[np.number]).columns
        for col in num_cols:
            self.df[f'{col}_log'] = np.log1p(self.df[col] - self.df[col].min() + 1)
        
        self.cleaning_log.append("Engineered new features")
        return self
    
    def aggregate(self, group_cols, agg_dict):
        """Group by and aggregate."""
        result = self.df.groupby(group_cols).agg(agg_dict).reset_index()
        self.cleaning_log.append(f"Aggregated by {group_cols}")
        return result
    
    def get_summary(self):
        """Print cleaning summary."""
        print("\n=== PIPELINE SUMMARY ===")
        for log in self.cleaning_log:
            print(f"  - {log}")
        print(f"\nFinal shape: {self.df.shape}")
        return self
    
    def save_clean_data(self, output_path):
        """Save cleaned data."""
        self.df.to_csv(output_path, index=False)
        print(f"Saved clean data to {output_path}")
        return self
    
    def visualize_summary(self):
        """Create summary visualizations."""
        fig, axes = plt.subplots(2, 2, figsize=(12, 8))
        
        # Numeric distributions
        num_cols = self.df.select_dtypes(include=[np.number]).columns[:4]
        for i, col in enumerate(num_cols):
            ax = axes[i // 2, i % 2]
            self.df[col].hist(bins=30, ax=ax, alpha=0.7)
            ax.set_title(f'Distribution of {col}')
        
        plt.tight_layout()
        plt.show()
        return self


# Usage example
if __name__ == "__main__":
    pipeline = DataPipeline("sales_data.csv")
    
    result = (pipeline
        .load_data('csv')
        .inspect_data()
        .clean_missing_values('fill_median', ['amount', 'quantity'])
        .clean_missing_values('fill_mode', ['category', 'region'])
        .remove_duplicates()
        .handle_outliers(['amount'], 'iqr', 2.0)
        .convert_types({
            'date': 'datetime',
            'region': 'category',
            'amount': 'numeric'
        })
        .clean_text_columns(['product_name', 'customer_name'])
        .engineer_features()
        .get_summary()
        .save_clean_data('cleaned_data.csv')
        .visualize_summary())
```

---

# References

1. Severance, C. (2016). *Python for Everybody: Exploring Data in Python 3*. CreateSpace.
2. Matthes, E. (2023). *Python Crash Course: A Hands-On, Project-Based Introduction to Programming* (3rd ed.). No Starch Press.
3. McKinney, W. (2022). *Python for Data Analysis: Data Wrangling with pandas, NumPy, and Jupyter* (3rd ed.). O'Reilly Media.
4. Lutz, M. (2013). *Learning Python* (5th ed.). O'Reilly Media.
5. VanderPlas, J. (2016). *Python Data Science Handbook*. O'Reilly Media.
6. Downey, A. B. (2012). *Think Python: How to Think Like a Computer Scientist* (2nd ed.). O'Reilly Media.
7. Ramalho, L. (2022). *Fluent Python* (2nd ed.). O'Reilly Media.
8. Chen, D. Y. (2018). *Pandas for Everyone*. Addison-Wesley.
9. Roumeliotis, R. (2022). *Python for Data Science: A Hands-On Introduction*. No Starch Press.
10. Beazley, D. M., & Jones, B. K. (2013). *Python Cookbook* (3rd ed.). O'Reilly Media.

---

*End of MIT505 - Programming Language Study Notes*
