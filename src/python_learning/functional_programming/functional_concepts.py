"""
Functional Programming Concepts
Map, Filter, Reduce, Generators, and Pure Functions
"""

from functools import reduce


def demonstrate_map_filter_reduce():
    """Demonstrates functional programming tools."""
    print("=" * 60)
    print("FUNCTIONAL PROGRAMMING: MAP, FILTER, REDUCE")
    print("=" * 60)
    
    numbers = [1, 2, 3, 4, 5]
    
    # Map
    print("\n1. MAP - Apply function to all elements")
    squared = list(map(lambda x: x**2, numbers))
    print(f"   numbers = {numbers}")
    print(f"   map(lambda x: x**2, numbers) = {squared}")
    
    # Filter
    print("\n2. FILTER - Keep only elements matching condition")
    even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
    print(f"   numbers = {numbers}")
    print(f"   filter(lambda x: x % 2 == 0, numbers) = {even_numbers}")
    
    # Reduce
    print("\n3. REDUCE - Combine elements into single value")
    total = reduce(lambda x, y: x + y, numbers)
    product = reduce(lambda x, y: x * y, numbers)
    print(f"   numbers = {numbers}")
    print(f"   reduce(lambda x, y: x + y, numbers) = {total}")
    print(f"   reduce(lambda x, y: x * y, numbers) = {product}")
    
    # Using map with custom function
    print("\n4. MAP WITH CUSTOM FUNCTION")
    def double(x):
        return x * 2
    
    doubled = list(map(double, numbers))
    print(f"   def double(x): return x * 2")
    print(f"   map(double, [1,2,3,4,5]) = {doubled}")
    
    print("\n" + "=" * 60)


def demonstrate_generators():
    """Demonstrates generators and lazy evaluation."""
    print("\n" + "=" * 60)
    print("FUNCTIONAL PROGRAMMING: GENERATORS")
    print("=" * 60)
    
    print("\n1. GENERATOR FUNCTION")
    def count_up_to(n):
        """Generator that yields numbers up to n."""
        i = 0
        while i < n:
            yield i
            i += 1
    
    print("   def count_up_to(n):")
    print("       i = 0")
    print("       while i < n:")
    print("           yield i")
    print("           i += 1")
    print("\n   gen = count_up_to(5)")
    print("   list(gen) = ", end="")
    gen = count_up_to(5)
    print(list(gen))
    
    print("\n2. GENERATOR EXPRESSION")
    print("   gen = (x**2 for x in range(5))")
    gen = (x**2 for x in range(5))
    print(f"   list(gen) = {list(gen)}")
    
    print("\n3. MEMORY EFFICIENCY")
    print("   List: [i for i in range(1000000)]  # allocates memory for all")
    print("   Generator: (i for i in range(1000000))  # lazy evaluation")
    
    print("\n4. FIBONACCI GENERATOR")
    def fibonacci(n):
        """Generate first n Fibonacci numbers."""
        a, b = 0, 1
        for _ in range(n):
            yield a
            a, b = b, a + b
    
    print("   def fibonacci(n):")
    print("       a, b = 0, 1")
    print("       for _ in range(n):")
    print("           yield a")
    print("           a, b = b, a + b")
    print(f"\n   list(fibonacci(8)) = {list(fibonacci(8))}")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    demonstrate_map_filter_reduce()
    demonstrate_generators()
