# Python Data Science & AI/ML Learning Project

A comprehensive, enterprise-standard Python learning project that takes you from fundamentals to advanced data science and machine learning concepts.

```
Python Fundamentals
    ├── Variables & Data Types
    ├── Control Flow (if/else, loops)
    ├── Functions & Decorators
    └── Exception Handling
          ↓
Data Structures & Algorithms
    ├── Lists, Tuples, Sets
    ├── Dictionaries
    └── List Comprehensions
          ↓
Object-Oriented Programming
    ├── Classes & Objects
    ├── Inheritance
    ├── Polymorphism
    └── Encapsulation
          ↓
Functional Programming
    ├── Map, Filter, Reduce
    ├── Generators
    └── Lambda Functions
          ↓
Data Science Libraries
    ├── NumPy (Numerical Computing)
    ├── Pandas (Data Manipulation)
    ├── Matplotlib & Seaborn (Visualization)
    └── Scipy (Scientific Computing)
          ↓
Machine Learning
    ├── Scikit-learn (ML Algorithms)
    ├── Classification
    ├── Regression
    ├── Clustering
    └── Model Evaluation
          ↓
Deep Learning
    ├── TensorFlow & Keras
    ├── Neural Networks
    ├── CNNs (Image Recognition)
    └── RNNs (Sequence Prediction)
          ↓
Natural Language Processing
    ├── Text Preprocessing
    ├── Sentiment Analysis
    ├── Named Entity Recognition
    └── Word Embeddings
```

## 📋 Table of Contents

- [Project Structure](#project-structure)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Module Breakdown](#module-breakdown)
- [Running Examples](#running-examples)
- [Testing](#testing)
- [Contributing](#contributing)

## 📁 Project Structure

```
python-ds-ai-ml/
├── src/
│   └── python_learning/              # Main package
│       ├── fundamentals/              # Python basics
│       │   ├── variables_and_types.py
│       │   ├── control_flow.py
│       │   └── functions.py
│       ├── data_structures/           # Lists, dicts, sets
│       │   └── structures.py
│       ├── oop/                       # Object-oriented concepts
│       │   └── oop_concepts.py
│       ├── functional_programming/    # Functional paradigm
│       │   └── functional_concepts.py
│       ├── data_science/              # NumPy, Pandas
│       │   ├── numpy_tutorial.py
│       │   └── pandas_tutorial.py
│       ├── machine_learning/          # Scikit-learn
│       │   └── sklearn_tutorial.py
│       ├── deep_learning/             # TensorFlow, Keras
│       │   └── tensorflow_tutorial.py
│       └── nlp/                       # Natural language processing
│           └── nlp_tutorial.py
├── examples/                          # Practical use cases
├── tests/                             # Unit and integration tests
├── docs/                              # Documentation
├── requirements.txt                   # Dependencies
├── pyproject.toml                     # Modern Python packaging
├── setup.py                           # Setup configuration
├── README.md                          # This file
└── .gitignore                         # Git ignore rules
```

## 💻 Installation

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)
- Optional: Virtual environment (recommended)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/python-ds-ai-ml.git
cd python-ds-ai-ml
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Using venv (built-in)
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
# Install core dependencies
pip install -r requirements.txt

# Or install in development mode with all extras
pip install -e ".[all]"
```

### Step 4: Verify Installation

```bash
# Run Python and import the package
python3 -c "import python_learning; print('✓ Installation successful!')"
```

## 🚀 Quick Start

### Run All Fundamentals Examples

```bash
# Run variables and types
python3 src/python_learning/fundamentals/variables_and_types.py

# Run control flow
python3 src/python_learning/fundamentals/control_flow.py

# Run functions and decorators
python3 src/python_learning/fundamentals/functions.py
```

### Run Data Science Examples

```bash
# NumPy tutorial
python3 src/python_learning/data_science/numpy_tutorial.py

# Pandas tutorial
python3 src/python_learning/data_science/pandas_tutorial.py
```

### Run Machine Learning Examples

```bash
# Scikit-learn classification and clustering
python3 src/python_learning/machine_learning/sklearn_tutorial.py
```

### Run Deep Learning Examples

```bash
# TensorFlow/Keras architecture examples
python3 src/python_learning/deep_learning/tensorflow_tutorial.py
```

### Run NLP Examples

```bash
# Natural language processing techniques
python3 src/python_learning/nlp/nlp_tutorial.py
```

## 📚 Module Breakdown

### 1. Python Fundamentals

**What You'll Learn:**
- Variables and dynamic typing
- Built-in data types (int, float, str, bool, list, dict, set, tuple)
- Control flow structures (if/elif/else)
- Loops (for, while) and loop control (break, continue)
- Function definition and arguments
- Decorators and function wrappers

**Files:**
- `variables_and_types.py` - Data types and conversions
- `control_flow.py` - Conditional statements and loops
- `functions.py` - Function definition and decorators

**Example:**
```python
# Variables and types
age = 25
name = "Alice"
height = 5.9
is_student = True

# Control flow
if age >= 18:
    print(f"{name} is an adult")

# Functions
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

# Decorators
@timer_decorator
def slow_function():
    time.sleep(1)
    return "Done"
```

### 2. Data Structures & Algorithms

**What You'll Learn:**
- Lists and list operations
- Tuples (immutable sequences)
- Dictionaries (key-value pairs)
- Sets (unique values)
- List comprehensions
- Dictionary comprehensions

**Files:**
- `structures.py` - All data structures with operations

**Example:**
```python
# Lists
fruits = ["apple", "banana", "cherry"]
squared = [x**2 for x in range(5)]

# Dictionaries
person = {"name": "Alice", "age": 25}
person["email"] = "alice@example.com"

# Sets
colors = {"red", "green", "blue"}
intersection = colors & {"red", "yellow"}
```

### 3. Object-Oriented Programming

**What You'll Learn:**
- Class definition and instantiation
- Attributes and methods
- Inheritance and polymorphism
- Encapsulation (public, protected, private)
- Special methods (`__init__`, `__str__`, `__repr__`)

**Files:**
- `oop_concepts.py` - Classes, inheritance, polymorphism

**Example:**
```python
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def speak(self):
        return f"{self.name} makes a sound"

class Dog(Animal):
    def speak(self):
        return f"{self.name} barks: Woof!"

# Usage
dog = Dog("Buddy", 3)
print(dog.speak())  # Output: Buddy barks: Woof!
```

### 4. Functional Programming

**What You'll Learn:**
- Map, Filter, Reduce functions
- Lambda expressions
- Generators and generator expressions
- Pure functions and immutability
- Function composition

**Files:**
- `functional_concepts.py` - Functional paradigm examples

**Example:**
```python
# Map, Filter, Reduce
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))
total = reduce(lambda x, y: x + y, numbers)

# Generators
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

# Usage
fib = list(fibonacci(8))  # [0, 1, 1, 2, 3, 5, 8, 13]
```

### 5. Data Science Libraries

#### 5.1 NumPy - Numerical Computing

**What You'll Learn:**
- Creating and manipulating arrays
- Mathematical operations
- Statistical functions
- Linear algebra
- Random number generation

**Files:**
- `numpy_tutorial.py` - NumPy fundamentals

**Example:**
```python
import numpy as np

# Arrays
arr = np.array([1, 2, 3, 4, 5])
matrix = np.random.rand(3, 3)

# Operations
mean = np.mean(arr)
std = np.std(arr)
dot_product = arr.dot([1, 1, 1, 1, 1])

# Linear algebra
inv_matrix = np.linalg.inv(matrix)
eigenvalues = np.linalg.eigvals(matrix)
```

#### 5.2 Pandas - Data Manipulation

**What You'll Learn:**
- DataFrames and Series
- Reading/writing data (CSV, Excel, SQL)
- Data cleaning and transformation
- Grouping and aggregation
- Joining and merging data

**Files:**
- `pandas_tutorial.py` - Pandas for data analysis

**Example:**
```python
import pandas as pd

# Create DataFrame
df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'Salary': [50000, 60000, 75000]
})

# Operations
average_salary = df['Salary'].mean()
by_department = df.groupby('Department')['Salary'].sum()
df_filtered = df[df['Age'] > 30]
```

### 6. Machine Learning

**What You'll Learn:**
- Classification algorithms (Logistic Regression, SVM, Random Forest)
- Regression algorithms
- Clustering (K-Means)
- Model evaluation and metrics
- Cross-validation and hyperparameter tuning

**Files:**
- `sklearn_tutorial.py` - Scikit-learn machine learning

**Use Case: Iris Flower Classification**
```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load data
iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target)

# Train model
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy:.4f}")
```

### 7. Deep Learning

**What You'll Learn:**
- Neural network architecture
- Convolutional Neural Networks (CNN)
- Recurrent Neural Networks (LSTM)
- Transfer learning
- Training and optimization

**Files:**
- `tensorflow_tutorial.py` - TensorFlow/Keras deep learning

**Example: Simple Neural Network**
```python
from tensorflow import keras

model = keras.Sequential([
    keras.layers.Dense(128, activation='relu', input_shape=(784,)),
    keras.layers.Dropout(0.2),
    keras.layers.Dense(64, activation='relu'),
    keras.layers.Dense(10, activation='softmax')
])

model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
model.fit(X_train, y_train, epochs=10, batch_size=32)
```

### 8. Natural Language Processing

**What You'll Learn:**
- Text preprocessing and tokenization
- Sentiment analysis
- Named Entity Recognition (NER)
- Word embeddings (Word2Vec, GloVe)
- Text classification

**Files:**
- `nlp_tutorial.py` - NLP techniques

**Example: Sentiment Analysis**
```python
from textblob import TextBlob

text = "I love this product! Excellent quality!"
blob = TextBlob(text)
polarity = blob.sentiment.polarity

if polarity > 0.1:
    print("Positive sentiment")
elif polarity < -0.1:
    print("Negative sentiment")
else:
    print("Neutral sentiment")
```

## 📖 Running Examples

### Interactive Mode with Jupyter Notebook

```bash
# Install Jupyter
pip install jupyter notebook

# Start Jupyter
jupyter notebook

# Create a new notebook and import modules
```

### Example Notebook Cells

```python
# Cell 1: Import modules
from src.python_learning.fundamentals import variables_and_types
from src.python_learning.data_science.numpy_tutorial import demonstrate_numpy

# Cell 2: Run examples
variables_and_types.demonstrate_variables_and_types()
```

## 🧪 Testing

### Run Unit Tests

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=src/python_learning --cov-report=html

# Run specific test file
pytest tests/test_fundamentals.py -v

# Run specific test
pytest tests/test_fundamentals.py::test_variables -v
```

### Creating Your Own Tests

```python
# Example test file: tests/test_example.py
import pytest
from src.python_learning.fundamentals.variables_and_types import demonstrate_variables_and_types

def test_variables_demonstration():
    """Test that variables demonstration runs without errors."""
    try:
        demonstrate_variables_and_types()
        assert True
    except Exception as e:
        assert False, f"Demonstration failed: {e}"
```

## 🎯 Learning Path

### Beginner (Weeks 1-2)
- ✓ Python Fundamentals
- ✓ Data Structures
- ✓ Control Flow

### Intermediate (Weeks 3-4)
- ✓ OOP Concepts
- ✓ Functional Programming
- ✓ Exception Handling

### Advanced (Weeks 5-8)
- ✓ NumPy & Pandas
- ✓ Data Visualization
- ✓ Scikit-learn basics

### Expert (Weeks 9-16)
- ✓ Advanced ML (SVM, Ensemble methods)
- ✓ Deep Learning (CNN, RNN)
- ✓ NLP applications

## 📝 Best Practices

### Code Style
- Follow PEP 8 guidelines
- Use meaningful variable names
- Add docstrings to functions
- Write comments for complex logic

### Running Code
```bash
# Format code with black
black src/

# Check code with flake8
flake8 src/

# Type checking with mypy
mypy src/

# Linting with pylint
pylint src/
```

### Example Code Quality

```python
"""
Module docstring explaining the purpose.
"""

def well_documented_function(x, y):
    """
    Brief description.
    
    Args:
        x: First parameter description
        y: Second parameter description
    
    Returns:
        Description of return value
    
    Example:
        >>> result = well_documented_function(1, 2)
        >>> print(result)
        3
    """
    # Implementation
    return x + y
```

## 🚀 Next Steps

1. **Practice Daily** - Run one example each day
2. **Modify Examples** - Change parameters and see results
3. **Build Projects** - Combine concepts to build mini-projects
4. **Explore Libraries** - Dive deeper into interesting libraries
5. **Contribute** - Share your learning and improvements

## 📚 Additional Resources

### Official Documentation
- [Python.org](https://www.python.org/doc/)
- [NumPy Documentation](https://numpy.org/doc/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Scikit-learn Documentation](https://scikit-learn.org/)
- [TensorFlow Documentation](https://www.tensorflow.org/)

### Online Courses
- [Python for Everybody](https://www.py4e.com/)
- [Fast.ai](https://www.fast.ai/)
- [Coursera Machine Learning](https://www.coursera.org/learn/machine-learning)

### Books
- "Python Crash Course" by Eric Matthes
- "Hands-On Machine Learning" by Aurélien Géron
- "Deep Learning" by Goodfellow, Bengio, and Courville

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file.

## 💬 Support

For questions or issues:
- Open an [Issue](https://github.com/yourusername/python-ds-ai-ml/issues)
- Check [Discussions](https://github.com/yourusername/python-ds-ai-ml/discussions)
- Email: support@example.com

## 🎓 Acknowledgments

- Python Community
- NumPy, Pandas, Scikit-learn teams
- TensorFlow/Keras team
- All open-source contributors

---

**Happy Learning! 🎉**

Last Updated: 2024
Version: 1.0.0
