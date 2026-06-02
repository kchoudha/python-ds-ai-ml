"""
Python Learning Project: From Fundamentals to Data Science & AI/ML

A comprehensive learning resource that covers:
- Python Fundamentals
- Data Structures and Algorithms
- Object-Oriented Programming
- Functional Programming
- Data Science (NumPy, Pandas, Matplotlib)
- Machine Learning (Scikit-learn)
- Deep Learning (TensorFlow, PyTorch)
- Natural Language Processing

Version: 1.0.0
"""

__version__ = "1.0.0"
__author__ = "Python Learning Community"
__license__ = "MIT"

from . import fundamentals
from . import data_structures
from . import oop
from . import functional_programming
from . import data_science
from . import machine_learning
from . import deep_learning
from . import nlp

__all__ = [
    "fundamentals",
    "data_structures",
    "oop",
    "functional_programming",
    "data_science",
    "machine_learning",
    "deep_learning",
    "nlp",
]
