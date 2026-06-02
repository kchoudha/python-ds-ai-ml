"""
Test suite for Python Fundamentals
"""

import sys
sys.path.insert(0, '/Users/sukriti/Developer/projects/python-ds-ai-ml/src')

import pytest


def test_integer_operations():
    """Test basic integer operations."""
    assert 5 + 3 == 8
    assert 5 - 3 == 2
    assert 5 * 3 == 15
    assert 5 / 2 == 2.5
    assert 5 // 2 == 2


def test_string_operations():
    """Test string operations."""
    text = "Python"
    assert text.lower() == "python"
    assert text.upper() == "PYTHON"
    assert len(text) == 6
    assert "Py" in text


def test_list_operations():
    """Test list operations."""
    numbers = [1, 2, 3, 4, 5]
    assert len(numbers) == 5
    assert numbers[0] == 1
    assert numbers[-1] == 5
    
    numbers.append(6)
    assert len(numbers) == 6
    
    squared = [x**2 for x in numbers if x <= 5]
    assert squared == [1, 4, 9, 16, 25]


def test_dictionary_operations():
    """Test dictionary operations."""
    person = {"name": "Alice", "age": 25}
    assert person["name"] == "Alice"
    assert person.get("age") == 25
    assert person.get("email", "not found") == "not found"
    
    person["email"] = "alice@example.com"
    assert "email" in person


def test_function_definition():
    """Test function definition and calling."""
    def add(x, y):
        return x + y
    
    assert add(2, 3) == 5
    assert add(10, 20) == 30


def test_lambda_functions():
    """Test lambda functions."""
    square = lambda x: x ** 2
    assert square(5) == 25
    
    numbers = [1, 2, 3, 4, 5]
    doubled = list(map(lambda x: x * 2, numbers))
    assert doubled == [2, 4, 6, 8, 10]


def test_list_comprehension():
    """Test list comprehension."""
    # Simple comprehension
    squares = [x**2 for x in range(5)]
    assert squares == [0, 1, 4, 9, 16]
    
    # With condition
    evens = [x for x in range(10) if x % 2 == 0]
    assert evens == [0, 2, 4, 6, 8]


def test_control_flow():
    """Test if/else statements."""
    age = 18
    if age >= 18:
        status = "adult"
    else:
        status = "minor"
    assert status == "adult"


def test_loops():
    """Test loop operations."""
    total = 0
    for i in range(5):
        total += i
    assert total == 10
    
    # While loop
    count = 0
    while count < 3:
        count += 1
    assert count == 3


def test_exception_handling():
    """Test exception handling."""
    try:
        result = 10 / 2
    except ZeroDivisionError:
        result = None
    
    assert result == 5


def test_tuple_immutability():
    """Test that tuples are immutable."""
    coordinates = (10, 20)
    assert coordinates[0] == 10
    assert coordinates[1] == 20
    
    # Tuples cannot be modified
    with pytest.raises(TypeError):
        coordinates[0] = 15


def test_set_operations():
    """Test set operations."""
    set1 = {1, 2, 3, 4}
    set2 = {3, 4, 5, 6}
    
    assert set1 & set2 == {3, 4}  # Intersection
    assert set1 | set2 == {1, 2, 3, 4, 5, 6}  # Union
    assert set1 - set2 == {1, 2}  # Difference


class TestClass:
    """Test class definitions."""
    
    def test_class_instantiation(self):
        """Test creating class instances."""
        class Dog:
            def __init__(self, name):
                self.name = name
            
            def bark(self):
                return f"{self.name} barks!"
        
        dog = Dog("Buddy")
        assert dog.name == "Buddy"
        assert dog.bark() == "Buddy barks!"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
