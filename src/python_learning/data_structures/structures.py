"""
Comprehensive Data Structures Examples
Lists, Tuples, Dictionaries, Sets, and their operations.
"""


def demonstrate_lists_and_tuples():
    """Lists are mutable, tuples are immutable."""
    print("=" * 60)
    print("LISTS AND TUPLES")
    print("=" * 60)
    
    # List operations
    print("\n1. LIST OPERATIONS")
    fruits = ["apple", "banana", "cherry"]
    print(f"   fruits = {fruits}")
    print(f"   fruits.append('date') → {fruits + ['date']}")
    print(f"   fruits.remove('banana') → {[f for f in fruits if f != 'banana']}")
    print(f"   fruits[1:] = {fruits[1:]}")
    
    # Tuple operations
    print("\n2. TUPLE OPERATIONS (Immutable)")
    coordinates = (10, 20, 30)
    print(f"   coordinates = {coordinates}")
    print(f"   coordinates[0] = {coordinates[0]}")
    print(f"   coordinates[1:] = {coordinates[1:]}")
    print(f"   Cannot modify: coordinates[0] = 100 → TypeError")
    
    # List comprehension
    print("\n3. LIST COMPREHENSION")
    numbers = [1, 2, 3, 4, 5]
    squared = [x**2 for x in numbers]
    evens = [x for x in numbers if x % 2 == 0]
    print(f"   numbers = {numbers}")
    print(f"   squared = [x**2 for x in numbers] = {squared}")
    print(f"   evens = [x for x in numbers if x % 2 == 0] = {evens}")
    
    print("\n" + "=" * 60)


def demonstrate_dictionaries():
    """Dictionaries are key-value pairs."""
    print("\n" + "=" * 60)
    print("DICTIONARIES")
    print("=" * 60)
    
    print("\n1. DICTIONARY CREATION AND ACCESS")
    person = {"name": "Alice", "age": 25, "city": "NYC"}
    print(f"   person = {person}")
    print(f"   person['name'] = '{person['name']}'")
    print(f"   person.get('age') = {person.get('age')}")
    
    print("\n2. DICTIONARY MODIFICATION")
    person['email'] = "alice@example.com"
    print(f"   After adding email: {person}")
    person['age'] = 26
    print(f"   After updating age: {person}")
    
    print("\n3. DICTIONARY ITERATION")
    print("   for key, value in person.items():")
    for key, value in person.items():
        print(f"     {key}: {value}")
    
    print("\n4. DICTIONARY COMPREHENSION")
    data = {'a': 1, 'b': 2, 'c': 3}
    squared = {k: v**2 for k, v in data.items()}
    print(f"   Original: {data}")
    print(f"   Squared: {squared}")
    
    print("\n" + "=" * 60)


def demonstrate_sets():
    """Sets contain unique values and support set operations."""
    print("\n" + "=" * 60)
    print("SETS")
    print("=" * 60)
    
    print("\n1. SET CREATION (Unique values)")
    colors = {"red", "green", "blue", "red"}
    print(f"   colors = {colors}")
    print(f"   len(colors) = {len(colors)} (duplicates removed)")
    
    print("\n2. SET OPERATIONS")
    set1 = {1, 2, 3, 4}
    set2 = {3, 4, 5, 6}
    print(f"   set1 = {set1}, set2 = {set2}")
    print(f"   set1 & set2 (intersection) = {set1 & set2}")
    print(f"   set1 | set2 (union) = {set1 | set2}")
    print(f"   set1 - set2 (difference) = {set1 - set2}")
    print(f"   set1 ^ set2 (symmetric diff) = {set1 ^ set2}")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    demonstrate_lists_and_tuples()
    demonstrate_dictionaries()
    demonstrate_sets()
