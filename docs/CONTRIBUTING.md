# Contributing to CryptoLabX

Thank you for your interest in contributing to CryptoLabX! This document outlines how to contribute meaningfully to the project.

---

## Code of Conduct

- Be respectful and professional
- Focus on learning and collaboration
- Provide constructive feedback
- Acknowledge and credit team members

---

## Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/2024ucp1107-dev/CryptoLabX_10_Daniel_krupa.git
cd CryptoLabX
```

### 2. Create a Branch for Your Work
```bash
git checkout -b feature/your-feature-name
```

### 3. Follow Development Standards
- Use Python 3.9+ features where appropriate
- Follow PEP 8 style guide
- Add docstrings to all functions and classes
- Write meaningful commit messages

---

## Development Workflow

### 1. Make Your Changes

Place your changes in the appropriate module:
- **Ciphers**: `classical/`
- **Attacks**: `attacks/`
- **Math utilities**: `math/`
- **Modern crypto**: `modern/`
- **General utilities**: `utils/`

### 2. Write Tests

Add tests in the `tests/` folder:
```bash
python -m pytest tests/
```

### 3. Update Documentation

- Update `README.md` if adding new features
- Add docstrings to your code
- Update `ARCHITECTURE.md` if changing structure
- Update `ROADMAP.md` for future plans

### 4. Commit Your Changes

Use descriptive commit messages:

```bash
git add .
git commit -m "[Feature] Add Caesar cipher implementation

- Implement Caesar class with encrypt/decrypt methods
- Add support for variable shift values (1-25)
- Include comprehensive docstrings"
```

### Commit Message Format

```
[Category] Short description (50 chars max)

Longer explanation of changes (if needed)
```

**Categories**:
- `[Feature]` — New feature or module
- `[Fix]` — Bug fix
- `[Docs]` — Documentation updates
- `[Refactor]` — Code refactoring without new features
- `[Test]` — Adding or updating tests
- `[Chore]` — Build, dependencies, configuration

### 5. Push and Create Pull Request

```bash
git push origin feature/your-feature-name
```

Then create a pull request on GitHub with:
- Clear description of changes
- Reference to related issues (if any)
- Test results and verification steps

---

## Code Style Guidelines

### Python Style (PEP 8)

```python
# Good: Clear variable names, proper spacing
def analyze_letter_frequency(text):
    """Calculate letter frequency in text.
    
    Args:
        text (str): Input text to analyze
        
    Returns:
        dict: Letter frequencies with counts
    """
    from collections import Counter
    
    letters = [c.lower() for c in text if c.isalpha()]
    return Counter(letters)

# Bad: Unclear naming, poor formatting
def freq(t):
    return Counter(c.lower() for c in t if c.isalpha())
```

### Docstring Format (Google Style)

```python
def encrypt_caesar(plaintext, shift):
    """Encrypt plaintext using Caesar cipher.
    
    Args:
        plaintext (str): Text to encrypt
        shift (int): Shift value (1-25)
        
    Returns:
        str: Encrypted ciphertext
        
    Raises:
        ValueError: If shift is not in range 1-25
        
    Example:
        >>> encrypt_caesar("hello", 3)
        "khoor"
    """
```

### File Structure

```python
"""Module description - one line summary."""

import standard_library
import third_party

from . import local_module


class MyClass:
    """Class description."""
    
    def method(self):
        """Method description."""
        pass


def function():
    """Function description."""
    pass


if __name__ == "__main__":
    # Example usage
    pass
```

---

## Testing Guidelines

### Running Tests

```bash
# Run all tests
python -m pytest tests/

# Run specific test file
python -m pytest tests/test_file_analyzer.py

# Run with verbose output
python -m pytest -v tests/

# Run with coverage report
python -m pytest --cov=. tests/
```

### Writing Tests

```python
# tests/test_file_analyzer.py
import unittest
from utils.file_analyzer import FileAnalyzer


class TestFileAnalyzer(unittest.TestCase):
    """Tests for FileAnalyzer class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.analyzer = FileAnalyzer()
    
    def test_analyze_simple_text(self):
        """Test analysis of simple text."""
        # Arrange
        test_file = "tests/fixtures/sample.txt"
        
        # Act
        result = self.analyzer.analyze_file(test_file)
        
        # Assert
        self.assertIsNotNone(result)
        self.assertGreater(result['total_characters'], 0)
        self.assertEqual(result['total_words'], 3)


if __name__ == '__main__':
    unittest.main()
```

---

## Adding a New Feature

### Example: Adding Caesar Cipher

#### 1. Create the implementation

**File**: `classical/caesar.py`
```python
"""Caesar Cipher - Classical substitution cipher."""


class CaesarCipher:
    """Implements Caesar cipher encryption and decryption."""
    
    def __init__(self, shift=3):
        """Initialize with shift value."""
        if not 1 <= shift <= 25:
            raise ValueError("Shift must be between 1 and 25")
        self.shift = shift
    
    def encrypt(self, plaintext):
        """Encrypt plaintext using Caesar cipher."""
        return self._transform(plaintext, self.shift)
    
    def decrypt(self, ciphertext):
        """Decrypt ciphertext using Caesar cipher."""
        return self._transform(ciphertext, -self.shift)
    
    def _transform(self, text, shift):
        """Transform text by shifting characters."""
        result = []
        for char in text:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                shifted = chr((ord(char) - base + shift) % 26 + base)
                result.append(shifted)
            else:
                result.append(char)
        return ''.join(result)
```

#### 2. Create tests

**File**: `tests/test_caesar.py`
```python
"""Tests for Caesar cipher implementation."""

import unittest
from classical.caesar import CaesarCipher


class TestCaesarCipher(unittest.TestCase):
    """Tests for CaesarCipher class."""
    
    def setUp(self):
        self.cipher = CaesarCipher(shift=3)
    
    def test_encrypt(self):
        plaintext = "hello"
        ciphertext = self.cipher.encrypt(plaintext)
        self.assertEqual(ciphertext, "khoor")
    
    def test_decrypt(self):
        ciphertext = "khoor"
        plaintext = self.cipher.decrypt(ciphertext)
        self.assertEqual(plaintext, "hello")
```

#### 3. Update main menu

**File**: `main.py`
```python
from classical.caesar import CaesarCipher

# In handle_encrypt():
def handle_encrypt():
    cipher = CaesarCipher(shift=3)
    plaintext = input("Enter text to encrypt: ")
    ciphertext = cipher.encrypt(plaintext)
    print(f"Encrypted: {ciphertext}")
    logger.log("ENCRYPT", f"Caesar cipher with shift 3")
```

#### 4. Update documentation

- Add to `README.md` under Features
- Add to `ROADMAP.md` with completion date
- Update `ARCHITECTURE.md` if changing structure

#### 5. Commit

```bash
git add classical/caesar.py tests/test_caesar.py main.py README.md
git commit -m "[Feature] Add Caesar cipher implementation

- Implement CaesarCipher class with encrypt/decrypt
- Support shift values 1-25
- Add comprehensive unit tests
- Integrate with main.py menu"
```

---

## Review Checklist

Before submitting code:

- [ ] Code follows PEP 8 style guide
- [ ] All functions have docstrings
- [ ] New features have comprehensive tests
- [ ] Tests pass: `pytest`
- [ ] Documentation updated (README, ARCHITECTURE, etc.)
- [ ] Commit messages are clear and descriptive
- [ ] No sensitive data committed (passwords, keys, etc.)
- [ ] `requirements.txt` updated if adding dependencies
- [ ] `.gitignore` covers all generated files

---

## Common Issues & Solutions

### Issue: "Import error when running main.py"
**Solution**: 
- Ensure you're in the project root directory
- Check `__init__.py` files exist in all module folders
- Verify Python path: `export PYTHONPATH="${PYTHONPATH}:$(pwd)"`

### Issue: "Merge conflict after git pull"
**Solution**:
```bash
# View conflicts
git status

# Edit conflicted files manually
# Then:
git add .
git commit -m "Resolve merge conflicts"
git push
```

### Issue: "Tests fail after my changes"
**Solution**:
```bash
# Run tests with verbose output
pytest -v tests/

# Check code coverage to identify gaps
pytest --cov=. tests/

# Run specific failing test
pytest tests/test_file.py::test_function -v
```

---

## Resources

- **Python Style Guide**: [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- **Git Workflow**: [Git Branching Model](https://nvie.com/posts/a-successful-git-branching-model/)
- **Testing**: [Pytest Documentation](https://docs.pytest.org/)
- **Cryptography**: [Cryptography.io](https://cryptography.io/)

---

## Questions?

- Open an issue on GitHub
- Email: [Add contact info]
- Check existing documentation

---

**Last Updated**: August 2026  
**Version**: 1.0
