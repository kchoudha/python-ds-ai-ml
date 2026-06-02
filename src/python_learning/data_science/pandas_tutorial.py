"""
Pandas: Data Manipulation and Analysis
Working with tabular data using DataFrames.

Key Concepts:
- DataFrames and Series
- Data loading and saving
- Data cleaning and transformation
- Grouping and aggregation
"""

import pandas as pd
import numpy as np


def demonstrate_pandas():
    """
    Demonstrates Pandas fundamentals.
    
    Use Case: Working with CSV files, databases, and tabular data
    """
    print("\n" + "=" * 70)
    print("DATA SCIENCE: Pandas - Data Manipulation")
    print("=" * 70)
    
    # Series creation
    print("\n1. SERIES (1D DATA)")
    series = pd.Series([10, 20, 30, 40], index=['a', 'b', 'c', 'd'])
    print(f"   Series([10, 20, 30, 40], index=['a','b','c','d'])")
    print(f"   {series}\n")
    
    # DataFrame creation
    print("\n2. DATAFRAME (2D DATA)")
    data = {
        'Name': ['Alice', 'Bob', 'Charlie', 'Diana'],
        'Age': [25, 30, 35, 28],
        'Salary': [50000, 60000, 75000, 55000],
        'Department': ['Sales', 'IT', 'IT', 'HR']
    }
    df = pd.DataFrame(data)
    print(f"   DataFrame with 4 employees:\n{df}\n")
    
    # DataFrame info
    print("\n3. DATAFRAME INFO")
    print(f"   df.shape = {df.shape}")
    print(f"   df.columns = {df.columns.tolist()}")
    print(f"   df.dtypes:\n{df.dtypes}\n")
    
    # Accessing data
    print("\n4. ACCESSING DATA")
    print(f"   df['Name'] = {df['Name'].tolist()}")
    print(f"   df.loc[0] = \n{df.loc[0]}\n")
    print(f"   df.iloc[0, 1] = {df.iloc[0, 1]}")
    
    # Statistical summary
    print("\n5. STATISTICAL SUMMARY")
    print(f"   df.describe():\n{df.describe()}\n")
    
    # Filtering
    print("\n6. FILTERING DATA")
    young_employees = df[df['Age'] < 30]
    print(f"   Employees under 30:\n{young_employees}\n")
    
    # Grouping and aggregation
    print("\n7. GROUPING AND AGGREGATION")
    print("   Salary by Department:")
    group_salary = df.groupby('Department')['Salary'].mean()
    print(f"   {group_salary}\n")
    
    # Adding new column
    print("\n8. ADDING NEW COLUMN")
    df['Bonus'] = df['Salary'] * 0.1
    print(f"   df['Bonus'] = df['Salary'] * 0.1\n{df}\n")
    
    print("=" * 70)


def demonstrate_data_cleaning():
    """
    Demonstrates data cleaning and preprocessing.
    
    Use Case: Real-world data often contains missing values and inconsistencies
    """
    print("\n" + "=" * 70)
    print("DATA CLEANING AND PREPROCESSING")
    print("=" * 70)
    
    # Create sample data with missing values
    data_with_missing = {
        'ID': [1, 2, 3, 4, 5],
        'Name': ['Alice', 'Bob', None, 'Diana', 'Eve'],
        'Age': [25, None, 35, 28, 32],
        'Score': [85, 90, 78, None, 88]
    }
    df = pd.DataFrame(data_with_missing)
    
    print("\n1. DATA WITH MISSING VALUES")
    print(f"{df}\n")
    
    print("\n2. HANDLING MISSING VALUES")
    print(f"   df.isnull().sum():\n{df.isnull().sum()}\n")
    
    print("\n3. DROPPING MISSING VALUES")
    df_dropped = df.dropna()
    print(f"   df.dropna():\n{df_dropped}\n")
    
    print("\n4. FILLING MISSING VALUES")
    df_filled = df.fillna(df.mean(numeric_only=True))
    print(f"   df.fillna(mean):\n{df_filled}\n")
    
    print("=" * 70)


if __name__ == "__main__":
    demonstrate_pandas()
    demonstrate_data_cleaning()
