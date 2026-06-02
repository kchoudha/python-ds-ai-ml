"""
NumPy: Numerical Computing
Core library for numerical computations in Python.

Key Concepts:
- Arrays and array operations
- Mathematical functions
- Linear algebra
- Random number generation
"""

import numpy as np


def demonstrate_numpy():
    """
    Demonstrates NumPy fundamentals.
    
    Use Case: Processing numerical data efficiently
    """
    print("=" * 70)
    print("DATA SCIENCE: NumPy - Numerical Computing")
    print("=" * 70)
    
    # Array creation
    print("\n1. ARRAY CREATION")
    arr1 = np.array([1, 2, 3, 4, 5])
    arr2 = np.arange(0, 10, 2)
    arr3 = np.linspace(0, 1, 5)
    print(f"   np.array([1,2,3,4,5]) = {arr1}")
    print(f"   np.arange(0, 10, 2) = {arr2}")
    print(f"   np.linspace(0, 1, 5) = {arr3}")
    
    # 2D arrays
    print("\n2. 2D ARRAYS (Matrices)")
    matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    print(f"   matrix = \n{matrix}")
    print(f"   matrix.shape = {matrix.shape}")
    print(f"   matrix[0, 0] = {matrix[0, 0]}")
    print(f"   matrix[1, :] = {matrix[1, :]}")
    
    # Array operations
    print("\n3. ARRAY OPERATIONS")
    a = np.array([1, 2, 3])
    b = np.array([4, 5, 6])
    print(f"   a = {a}, b = {b}")
    print(f"   a + b = {a + b}")
    print(f"   a * b = {a * b}")
    print(f"   a.dot(b) = {a.dot(b)}")  # Dot product
    
    # Statistical operations
    print("\n4. STATISTICAL OPERATIONS")
    data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    print(f"   data = {data}")
    print(f"   np.mean(data) = {np.mean(data)}")
    print(f"   np.std(data) = {np.std(data):.2f}")
    print(f"   np.sum(data) = {np.sum(data)}")
    print(f"   np.max(data) = {np.max(data)}")
    
    # Random numbers
    print("\n5. RANDOM NUMBER GENERATION")
    np.random.seed(42)
    random_arr = np.random.rand(5)
    random_int = np.random.randint(1, 100, 5)
    print(f"   np.random.rand(5) = {random_arr}")
    print(f"   np.random.randint(1, 100, 5) = {random_int}")
    
    # Broadcasting
    print("\n6. BROADCASTING")
    matrix = np.array([[1, 2, 3], [4, 5, 6]])
    scalar = 10
    print(f"   matrix = \n{matrix}")
    print(f"   matrix + 10 = \n{matrix + scalar}")
    
    print("\n" + "=" * 70)


if __name__ == "__main__":
    demonstrate_numpy()
