"""
Variables and Data Types
Learning fundamental concepts of Python variables, data types, and operations.

Key Concepts:
- Dynamic typing
- Built-in data types (int, float, str, bool, list, dict, set, tuple)
- Type conversions
- String operations
"""


def demonstrate_variables_and_types():
    """
    Demonstrates Python variables and data types.
    
    Output:
        Prints examples of various Python data types and their operations.
    """
    print("=" * 60)
    print("VARIABLES AND DATA TYPES")
    print("=" * 60)
    
    # Integers
    print("\n1. INTEGERS")
    age = 25
    temperature = -5
    print(f"   age = {age} (type: {type(age).__name__})")
    print(f"   temperature = {temperature} (type: {type(temperature).__name__})")
    print(f"   age + 5 = {age + 5}")
    
    # Floats
    print("\n2. FLOATS")
    height = 5.9
    pi = 3.14159
    print(f"   height = {height} (type: {type(height).__name__})")
    print(f"   pi = {pi}")
    print(f"   height * 2 = {height * 2}")
    
    # Strings
    print("\n3. STRINGS")
    name = "Alice"
    greeting = "Hello, World!"
    print(f"   name = '{name}' (type: {type(name).__name__})")
    print(f"   greeting = '{greeting}'")
    print(f"   name.upper() = '{name.upper()}'")
    print(f"   len(name) = {len(name)}")
    
    # Booleans
    print("\n4. BOOLEANS")
    is_student = True
    is_adult = False
    print(f"   is_student = {is_student} (type: {type(is_student).__name__})")
    print(f"   is_adult = {is_adult}")
    print(f"   is_student and is_adult = {is_student and is_adult}")
    
    # Lists
    print("\n5. LISTS")
    fruits = ["apple", "banana", "cherry"]
    numbers = [1, 2, 3, 4, 5]
    print(f"   fruits = {fruits}")
    print(f"   numbers = {numbers}")
    print(f"   fruits[0] = '{fruits[0]}'")
    print(f"   numbers[-1] = {numbers[-1]}")
    fruits.append("date")
    print(f"   After append('date'): {fruits}")
    
    # Tuples (immutable)
    print("\n6. TUPLES (Immutable)")
    coordinates = (10, 20)
    rgb = (255, 128, 0)
    print(f"   coordinates = {coordinates}")
    print(f"   rgb = {rgb}")
    print(f"   coordinates[0] = {coordinates[0]}")
    
    # Dictionaries
    print("\n7. DICTIONARIES")
    person = {"name": "Bob", "age": 30, "city": "New York"}
    print(f"   person = {person}")
    print(f"   person['name'] = '{person['name']}'")
    print(f"   person['age'] = {person['age']}")
    person["email"] = "bob@example.com"
    print(f"   After adding email: {person}")
    
    # Sets
    print("\n8. SETS (Unique values)")
    colors = {"red", "green", "blue", "red"}  # Note: duplicate 'red'
    print(f"   colors = {colors}")
    print(f"   len(colors) = {len(colors)} (duplicates removed)")
    
    # Type Conversion
    print("\n9. TYPE CONVERSIONS")
    str_number = "42"
    number = int(str_number)
    print(f"   str_number = '{str_number}' → int: {number}")
    print(f"   float('3.14') = {float('3.14')}")
    print(f"   str(123) = '{str(123)}'")
    print(f"   bool(0) = {bool(0)}, bool(1) = {bool(1)}")
    
    print("\n" + "=" * 60)


def demonstrate_string_operations():
    """
    Demonstrates advanced string operations.
    
    Output:
        Prints examples of string methods and manipulations.
    """
    print("\n" + "=" * 60)
    print("STRING OPERATIONS")
    print("=" * 60)
    
    text = "Python Programming"
    
    print(f"\nOriginal string: '{text}'")
    print(f"\n1. Case Operations:")
    print(f"   .upper() = '{text.upper()}'")
    print(f"   .lower() = '{text.lower()}'")
    print(f"   .title() = '{text.title()}'")
    
    print(f"\n2. Searching:")
    print(f"   .find('Python') = {text.find('Python')}")
    print(f"   .find('Java') = {text.find('Java')}")
    print(f"   'Python' in text = {'Python' in text}")
    
    print(f"\n3. Splitting and Joining:")
    words = text.split()
    print(f"   .split() = {words}")
    print(f"   ' - '.join(words) = '{' - '.join(words)}'")
    
    print(f"\n4. Replacing:")
    new_text = text.replace("Programming", "Development")
    print(f"   .replace('Programming', 'Development') = '{new_text}'")
    
    print(f"\n5. Stripping:")
    padded = "   Hello World   "
    print(f"   Original: '{padded}'")
    print(f"   .strip() = '{padded.strip()}'")
    print(f"   .lstrip() = '{padded.lstrip()}'")
    
    print(f"\n6. Formatting:")
    name = "Alice"
    age = 25
    print(f"   Using f-strings: f'{{name}} is {{age}}' = 'Alice is 25'")
    print(f"   Using .format(): '{{}} is {{}}'.format('Bob', 30) = 'Bob is 30'")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    demonstrate_variables_and_types()
    demonstrate_string_operations()
