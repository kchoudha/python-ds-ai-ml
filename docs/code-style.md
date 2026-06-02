# Code Style Guide

This project follows PEP 8 and uses automated tools to maintain code quality.

## Formatting

Code is automatically formatted with Black:

```bash
black src/ tests/ examples/
```

Target line length: 100 characters

## Imports

Organize imports with isort:

```bash
isort src/ tests/ examples/
```

Order:
1. Standard library
2. Third-party packages
3. Local imports

## Naming Conventions

- **Variables/Functions**: `snake_case`
- **Classes**: `PascalCase`
- **Constants**: `UPPER_SNAKE_CASE`
- **Private/Protected**: Prefix with `_` or `__`

## Documentation

All modules, classes, and functions must have docstrings:

```python
def function_name(param1, param2):
    """
    Brief description.
    
    Args:
        param1: Parameter description
        param2: Parameter description
    
    Returns:
        Return value description
    
    Raises:
        ExceptionType: When exception occurs
    
    Example:
        >>> function_name(1, 2)
        3
    """
    # Implementation
    pass
```

## Type Hints

Use type hints for better code clarity:

```python
def add(x: int, y: int) -> int:
    """Add two numbers."""
    return x + y

from typing import List, Dict, Optional

def process_items(items: List[str]) -> Dict[str, int]:
    """Process items."""
    return {}
```

## Comments

- Use `#` for inline comments
- Explain **why**, not **what**
- Keep comments up-to-date

## Testing

All new features must have tests:

```python
def test_function_name():
    """Test function_name behavior."""
    assert function_name(1, 2) == 3
```

## Tools

### Check Code Quality

```bash
# Format check
black --check src/ tests/

# Linting
flake8 src/ tests/

# Type checking
mypy src/

# Pylint
pylint src/
```

### Auto-Fix Issues

```bash
# Format code
black src/ tests/

# Sort imports
isort src/ tests/
```

## Pre-commit Hooks

Optional: Set up pre-commit hooks to run checks automatically:

```bash
pip install pre-commit
pre-commit install
```

## Line Length

Maximum 100 characters per line.

## Class Structure

```python
class MyClass:
    """Class docstring."""
    
    # Class variables
    class_var = "value"
    
    def __init__(self, param):
        """Initialize the instance."""
        self.instance_var = param
    
    def public_method(self):
        """Public method docstring."""
        pass
    
    def _protected_method(self):
        """Protected method (for internal use)."""
        pass
    
    def __private_method(self):
        """Private method (name-mangled)."""
        pass
```

## Error Handling

```python
try:
    # Code that might raise exception
    result = risky_operation()
except SpecificError as e:
    # Handle specific error
    logger.error(f"Error occurred: {e}")
except Exception as e:
    # Generic fallback
    raise
finally:
    # Cleanup code
    cleanup()
```

## Performance Considerations

- Avoid premature optimization
- Use generators for large datasets
- Cache expensive computations
- Use appropriate data structures

## Security

- Validate user inputs
- Use secure defaults
- Keep dependencies updated
- Don't commit secrets

## Documentation Comments

```python
# TODO: Implement feature X
# FIXME: Bug in feature Y
# NOTE: Important consideration
# WARNING: Potential issue
```
