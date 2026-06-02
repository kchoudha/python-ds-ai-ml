# Documentation

## Getting Started

- [Installation Guide](../README.md#installation)
- [Quick Start](../README.md#quick-start)
- [Learning Path](../README.md#learning-path)

## Module Documentation

### Python Fundamentals
- Variables and Data Types
- Control Flow
- Functions and Decorators
- Exception Handling

### Data Structures
- Lists and Tuples
- Dictionaries
- Sets
- Comprehensions

### Object-Oriented Programming
- Classes and Objects
- Inheritance
- Polymorphism
- Encapsulation

### Functional Programming
- Map, Filter, Reduce
- Generators
- Lambda Functions

### Data Science
- NumPy: Numerical Computing
- Pandas: Data Manipulation
- Matplotlib: Data Visualization

### Machine Learning
- Scikit-learn: ML Algorithms
- Classification
- Regression
- Clustering

### Deep Learning
- TensorFlow/Keras
- Neural Networks
- CNN
- RNN/LSTM

### Natural Language Processing
- Text Preprocessing
- Sentiment Analysis
- NER
- Word Embeddings

## Best Practices

- [Code Style Guide](./code-style.md)
- [Testing Guide](./testing.md)
- [Contributing Guide](../CONTRIBUTING.md)

## API Reference

Each module includes docstrings and examples. Access them via:

```python
import python_learning
help(python_learning.fundamentals)
```

## FAQ

**Q: How do I run a specific example?**
A: Execute the module directly: `python3 src/python_learning/fundamentals/variables_and_types.py`

**Q: Can I use this project for my own learning?**
A: Yes! Fork the repository and customize it for your needs.

**Q: How do I contribute?**
A: See [CONTRIBUTING.md](../CONTRIBUTING.md)

## Troubleshooting

### Import Errors
Ensure you've activated the virtual environment and installed dependencies:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Missing Dependencies
Some modules require optional dependencies. Install them:
```bash
pip install -e ".[all]"
```

### Test Failures
Make sure you're using Python 3.9 or higher:
```bash
python3 --version
```

## Support

- Check the [README](../README.md)
- Review [existing issues](https://github.com/yourusername/python-ds-ai-ml/issues)
- Create a [new issue](https://github.com/yourusername/python-ds-ai-ml/issues/new)
