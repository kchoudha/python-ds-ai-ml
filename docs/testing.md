# Testing Guide

This project uses pytest for testing. Here's how to write and run tests.

## Running Tests

```bash
# Run all tests
pytest

# Run specific file
pytest tests/test_fundamentals.py

# Run specific test
pytest tests/test_fundamentals.py::test_variables

# Run with verbose output
pytest -v

# Run with coverage report
pytest --cov=src/python_learning --cov-report=html

# Run with specific markers
pytest -m "not slow"
```

## Writing Tests

### Basic Test Structure

```python
import pytest

def test_basic_function():
    """Test basic function behavior."""
    result = function_under_test()
    assert result == expected_value
```

### Using Fixtures

```python
import pytest

@pytest.fixture
def sample_data():
    """Fixture providing test data."""
    return [1, 2, 3, 4, 5]

def test_with_fixture(sample_data):
    """Test using fixture."""
    assert len(sample_data) == 5
```

### Parametrized Tests

```python
import pytest

@pytest.mark.parametrize("input,expected", [
    (1, 2),
    (2, 4),
    (3, 6),
])
def test_double(input, expected):
    """Test double function with multiple inputs."""
    assert double(input) == expected
```

### Exception Testing

```python
import pytest

def test_exception_raised():
    """Test that exception is raised."""
    with pytest.raises(ValueError):
        function_that_raises_error()

def test_exception_message():
    """Test exception message."""
    with pytest.raises(ValueError, match="error message"):
        function_that_raises_error()
```

### Class-based Tests

```python
class TestClassName:
    """Test class for grouping related tests."""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup for each test."""
        self.data = [1, 2, 3]
    
    def test_method_one(self):
        """Test method one."""
        assert len(self.data) == 3
    
    def test_method_two(self):
        """Test method two."""
        assert 1 in self.data
```

## Test Organization

```
tests/
├── __init__.py
├── conftest.py              # Shared fixtures
├── test_fundamentals.py
├── test_data_structures.py
├── test_oop.py
├── test_functional.py
├── test_data_science.py
├── test_machine_learning.py
├── test_deep_learning.py
└── test_nlp.py
```

## Best Practices

### 1. Naming
- Test files start with `test_`
- Test functions start with `test_`
- Use descriptive names

### 2. Single Responsibility
Each test should verify one thing:

```python
# Good
def test_add_positive_numbers():
    assert add(2, 3) == 5

def test_add_negative_numbers():
    assert add(-2, -3) == -5

# Avoid
def test_add():
    assert add(2, 3) == 5
    assert add(-2, -3) == -5
    assert add(0, 0) == 0
```

### 3. Arrange-Act-Assert (AAA)

```python
def test_user_creation():
    """Test creating a new user."""
    # Arrange
    name = "Alice"
    age = 25
    
    # Act
    user = User(name, age)
    
    # Assert
    assert user.name == name
    assert user.age == age
```

### 4. Don't Test Implementation Details

```python
# Avoid testing private methods
def test_private_method():
    obj = MyClass()
    obj._private_method()  # Bad practice

# Instead test public interface
def test_public_behavior():
    obj = MyClass()
    result = obj.public_method()
    assert result == expected
```

### 5. Use Mocking for External Dependencies

```python
from unittest.mock import patch, MagicMock

def test_external_api():
    """Test function that calls external API."""
    with patch('requests.get') as mock_get:
        mock_get.return_value.status_code = 200
        result = function_using_api()
        assert result is not None
```

## Coverage

Check test coverage:

```bash
# Generate coverage report
pytest --cov=src/python_learning --cov-report=html

# View report (opens in browser)
open htmlcov/index.html
```

Aim for >80% coverage, but focus on meaningful tests.

## Continuous Integration

Tests run automatically on:
- Push to main/develop branches
- Pull requests
- On schedule (daily)

See `.github/workflows/python-tests.yml` for CI configuration.

## Debugging Tests

```bash
# Run with debugging
pytest -vv --tb=long

# Drop into debugger on failure
pytest --pdb

# Show print statements
pytest -s

# Run only failed tests from last run
pytest --lf

# Run last failed test
pytest --ff
```

## Test Markers

Use markers to categorize tests:

```python
@pytest.mark.slow
def test_slow_operation():
    pass

@pytest.mark.integration
def test_database_operation():
    pass

# Run excluding slow tests
pytest -m "not slow"
```

Configure markers in `pyproject.toml`:

```toml
[tool.pytest.ini_options]
markers = [
    "slow: marks tests as slow",
    "integration: marks tests as integration",
]
```

## Common Issues

### Import Errors in Tests
Ensure `src` is in Python path:

```python
import sys
sys.path.insert(0, '/path/to/src')
```

Or configure in `conftest.py`

### Test Data
Keep test data small and focused:
- Use fixtures for shared data
- Use factories for complex objects
- Avoid external dependencies

### Flaky Tests
Avoid tests that:
- Depend on system time
- Depend on external services
- Have race conditions
- Depend on test execution order

Use deterministic test data and mocking.
