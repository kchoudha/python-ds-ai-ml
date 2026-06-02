"""
Control Flow: If/Else, Loops, Exception Handling
Learning conditional statements, loops, and error handling.

Key Concepts:
- if, elif, else statements
- for and while loops
- break, continue, pass
- try, except, finally
"""


def demonstrate_if_else():
    """
    Demonstrates if/elif/else statements.
    
    Output:
        Prints examples of conditional logic.
    """
    print("=" * 60)
    print("CONTROL FLOW: IF/ELIF/ELSE")
    print("=" * 60)
    
    # Simple if-else
    print("\n1. SIMPLE IF-ELSE")
    age = 18
    if age >= 18:
        print(f"   Age {age}: You are an adult")
    else:
        print(f"   Age {age}: You are a minor")
    
    # Multiple conditions
    print("\n2. MULTIPLE CONDITIONS (if-elif-else)")
    score = 85
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    else:
        grade = "F"
    print(f"   Score {score}: Grade {grade}")
    
    # Nested conditions
    print("\n3. NESTED CONDITIONS")
    is_student = True
    gpa = 3.8
    if is_student:
        if gpa >= 3.5:
            print(f"   You are a student with good GPA ({gpa})")
        else:
            print(f"   You are a student with average GPA ({gpa})")
    else:
        print("   You are not a student")
    
    # Logical operators
    print("\n4. LOGICAL OPERATORS (and, or, not)")
    age = 25
    has_license = True
    if age >= 18 and has_license:
        print(f"   Age {age}, has_license {has_license}: Can drive")
    
    is_weekend = True
    has_work = False
    if is_weekend or not has_work:
        print(f"   Weekend: {is_weekend}, Has work: {has_work}: Can relax")
    
    # Ternary operator
    print("\n5. TERNARY OPERATOR (conditional expression)")
    status = "Adult" if age >= 18 else "Minor"
    print(f"   status = 'Adult' if age >= 18 else 'Minor' → '{status}'")
    
    print("\n" + "=" * 60)


def demonstrate_loops():
    """
    Demonstrates for and while loops.
    
    Output:
        Prints examples of loop structures.
    """
    print("\n" + "=" * 60)
    print("CONTROL FLOW: LOOPS")
    print("=" * 60)
    
    # For loop - iterating over a list
    print("\n1. FOR LOOP - ITERATING OVER LIST")
    fruits = ["apple", "banana", "cherry"]
    for fruit in fruits:
        print(f"   - {fruit}")
    
    # For loop with range
    print("\n2. FOR LOOP - WITH RANGE()")
    print("   for i in range(5):")
    for i in range(5):
        print(f"     {i}", end=" ")
    print("\n")
    
    # For loop with enumerate
    print("\n3. FOR LOOP - WITH ENUMERATE()")
    colors = ["red", "green", "blue"]
    for index, color in enumerate(colors):
        print(f"   {index}: {color}")
    
    # For loop with dictionary
    print("\n4. FOR LOOP - ITERATING OVER DICTIONARY")
    person = {"name": "Alice", "age": 25, "city": "NYC"}
    for key, value in person.items():
        print(f"   {key}: {value}")
    
    # While loop
    print("\n5. WHILE LOOP")
    print("   count = 0; while count < 3:")
    count = 0
    while count < 3:
        print(f"     Count: {count}")
        count += 1
    
    # Break and continue
    print("\n6. BREAK AND CONTINUE")
    print("   for i in range(5):")
    print("       if i == 2: continue")
    print("       if i == 4: break")
    for i in range(5):
        if i == 2:
            continue
        if i == 4:
            break
        print(f"     {i}", end=" ")
    print("\n")
    
    # Nested loops
    print("\n7. NESTED LOOPS")
    print("   for i in range(3):")
    print("       for j in range(2):")
    for i in range(3):
        for j in range(2):
            print(f"     ({i},{j})", end=" ")
    print("\n")
    
    print("\n" + "=" * 60)


def demonstrate_exception_handling():
    """
    Demonstrates try, except, finally blocks.
    
    Output:
        Prints examples of exception handling.
    """
    print("\n" + "=" * 60)
    print("EXCEPTION HANDLING")
    print("=" * 60)
    
    # Basic try-except
    print("\n1. BASIC TRY-EXCEPT")
    try:
        result = 10 / 2
        print(f"   10 / 2 = {result}")
    except ZeroDivisionError:
        print("   Cannot divide by zero!")
    
    # Handling specific exceptions
    print("\n2. SPECIFIC EXCEPTION HANDLING")
    try:
        numbers = [1, 2, 3]
        print(f"   numbers[5] = {numbers[5]}")
    except IndexError:
        print("   Index out of range!")
    except ValueError:
        print("   Invalid value!")
    
    # Multiple exception handling
    print("\n3. MULTIPLE EXCEPTION HANDLING")
    try:
        # This will raise ValueError
        value = int("abc")
    except (ValueError, TypeError) as e:
        print(f"   Error caught: {type(e).__name__}")
    
    # Try-except-else
    print("\n4. TRY-EXCEPT-ELSE")
    try:
        x = 10
        result = x / 2
    except ZeroDivisionError:
        print("   Division by zero!")
    else:
        print(f"   Operation successful: {result}")
    
    # Try-except-finally
    print("\n5. TRY-EXCEPT-FINALLY")
    try:
        file = open("/tmp/test.txt", "r")
        print("   File opened (if exists)")
    except FileNotFoundError:
        print("   File not found!")
    finally:
        print("   Cleanup code runs regardless of exception")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    demonstrate_if_else()
    demonstrate_loops()
    demonstrate_exception_handling()
