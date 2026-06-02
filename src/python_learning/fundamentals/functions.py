"""
Functions and Decorators
Learning function definition, arguments, decorators, and functional concepts.

Key Concepts:
- Function definition and calling
- Parameters and return values
- Default arguments and keyword arguments
- *args and **kwargs
- Decorators
- Lambda functions
"""


def demonstrate_functions():
    """
    Demonstrates function concepts.
    
    Output:
        Prints examples of various function patterns.
    """
    print("=" * 60)
    print("FUNCTIONS")
    print("=" * 60)
    
    # Basic function
    print("\n1. BASIC FUNCTION")
    def greet(name):
        """A simple greeting function."""
        return f"Hello, {name}!"
    
    result = greet("Alice")
    print(f"   greet('Alice') = '{result}'")
    
    # Function with default arguments
    print("\n2. DEFAULT ARGUMENTS")
    def power(x, exponent=2):
        """Calculate x raised to the power of exponent."""
        return x ** exponent
    
    print(f"   power(5) = {power(5)}")
    print(f"   power(5, 3) = {power(5, 3)}")
    
    # Function with keyword arguments
    print("\n3. KEYWORD ARGUMENTS")
    def create_profile(name, age, city="Unknown"):
        """Create a user profile."""
        return f"{name}, age {age}, from {city}"
    
    print(f"   create_profile('Bob', 30) = {create_profile('Bob', 30)}")
    print(f"   create_profile('Bob', 30, city='NYC') = {create_profile('Bob', 30, city='NYC')}")
    
    # *args - Variable number of positional arguments
    print("\n4. *ARGS - VARIABLE POSITIONAL ARGUMENTS")
    def sum_numbers(*args):
        """Sum any number of arguments."""
        return sum(args)
    
    print(f"   sum_numbers(1, 2, 3) = {sum_numbers(1, 2, 3)}")
    print(f"   sum_numbers(1, 2, 3, 4, 5) = {sum_numbers(1, 2, 3, 4, 5)}")
    
    # **kwargs - Keyword arguments
    print("\n5. **KWARGS - KEYWORD ARGUMENTS")
    def print_kwargs(**kwargs):
        """Print all keyword arguments."""
        for key, value in kwargs.items():
            print(f"   {key}: {value}")
    
    print("   print_kwargs(name='Alice', age=25, city='NYC'):")
    print_kwargs(name='Alice', age=25, city='NYC')
    
    # Combining *args and **kwargs
    print("\n6. COMBINING *ARGS AND **KWARGS")
    def flexible_function(a, b, *args, **kwargs):
        """A flexible function accepting multiple arguments."""
        print(f"   a={a}, b={b}")
        print(f"   args={args}")
        print(f"   kwargs={kwargs}")
    
    flexible_function(1, 2, 3, 4, name="test", value=100)
    
    # Lambda functions
    print("\n7. LAMBDA FUNCTIONS")
    square = lambda x: x ** 2
    print(f"   square = lambda x: x ** 2")
    print(f"   square(5) = {square(5)}")
    
    numbers = [1, 2, 3, 4, 5]
    squared = list(map(lambda x: x ** 2, numbers))
    print(f"   map(lambda x: x ** 2, [1,2,3,4,5]) = {squared}")
    
    even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
    print(f"   filter(lambda x: x % 2 == 0, [1,2,3,4,5]) = {even_numbers}")
    
    print("\n" + "=" * 60)


def demonstrate_decorators():
    """
    Demonstrates decorators.
    
    Output:
        Prints examples of function decorators.
    """
    print("\n" + "=" * 60)
    print("DECORATORS")
    print("=" * 60)
    
    # Simple decorator
    print("\n1. SIMPLE DECORATOR")
    def simple_decorator(func):
        """A simple decorator that wraps a function."""
        def wrapper():
            print("   [Before function call]")
            func()
            print("   [After function call]")
        return wrapper
    
    @simple_decorator
    def say_hello():
        print("   Hello!")
    
    print("   @simple_decorator")
    print("   def say_hello():")
    print("       print('Hello!')")
    print("\n   Calling say_hello():")
    say_hello()
    
    # Decorator with arguments
    print("\n2. DECORATOR WITH ARGUMENTS")
    def repeat(times):
        """Decorator that repeats function call."""
        def decorator(func):
            def wrapper(*args, **kwargs):
                for i in range(times):
                    func(*args, **kwargs)
            return wrapper
        return decorator
    
    @repeat(3)
    def say_goodbye():
        print("   Goodbye!")
    
    print("   @repeat(3)")
    print("   def say_goodbye():")
    print("       print('Goodbye!')")
    print("\n   Calling say_goodbye():")
    say_goodbye()
    
    # Timing decorator
    print("\n3. TIMING DECORATOR")
    import time
    
    def timer_decorator(func):
        """Decorator that measures execution time."""
        def wrapper(*args, **kwargs):
            start = time.time()
            result = func(*args, **kwargs)
            end = time.time()
            print(f"   Execution time: {end - start:.4f} seconds")
            return result
        return wrapper
    
    @timer_decorator
    def slow_function():
        time.sleep(0.1)
        return "Done"
    
    print("   @timer_decorator")
    print("   def slow_function():")
    print("       time.sleep(0.1)")
    print("       return 'Done'")
    print("\n   Calling slow_function():")
    result = slow_function()
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    demonstrate_functions()
    demonstrate_decorators()
