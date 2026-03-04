# Quick-Calc Calculator

## Project Description

Quick-Calc is a simple yet robust calculator application implemented in Python that performs basic arithmetic operations including addition, subtraction, multiplication, and division. The application features comprehensive error handling (particularly for division by zero), a clean command-line interface, and demonstrates professional software testing practices with both unit and integration test coverage.

## Features

- **Addition**: Add two numbers together
- **Subtraction**: Subtract one number from another
- **Multiplication**: Multiply two numbers
- **Division**: Divide numbers with proper zero-division error handling
- **Clear**: Reset calculator state to zero
- **Command-line Interface**: Simple text-based interaction

## Setup Instructions

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/swe-testing-assignment.git
cd swe-testing-assignment
```

2. (Optional but recommended) Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### Running the Application

To start the calculator in command-line mode:

```bash
python calculator.py
```

Example usage:
```
Enter calculation (e.g., 5 + 3): 5 + 3
Result: 8

Enter calculation (e.g., 5 + 3): 10 / 2
Result: 5.0

Enter calculation (e.g., 5 + 3): c
Display: 0

Enter calculation (e.g., 5 + 3): q
Goodbye!
```

## How to Run Tests

Execute all tests (unit and integration) with a single command:

```bash
pytest
```

For verbose output with test names:

```bash
pytest -v
```

To run with coverage report:

```bash
pytest --cov=calculator --cov-report=term-missing
```

To run only unit tests:

```bash
pytest test_calculator.py
```

To run only integration tests:

```bash
pytest test_integration.py
```

## Testing Framework Research

### Comparative Analysis: Pytest vs Unittest

For this project, I evaluated two popular Python testing frameworks:

**Pytest** is a modern, feature-rich testing framework that emphasizes simplicity and scalability. Its key advantages include intuitive assert statements (no need for `self.assertEqual`), powerful fixtures for test setup, excellent plugin ecosystem, parametrized testing support, and clear, readable output. Pytest automatically discovers tests and requires less boilerplate code, making tests faster to write and easier to maintain. Its fixture system is particularly powerful for managing test dependencies and shared resources.

**Unittest** is Python's built-in testing framework, inspired by Java's JUnit. It follows a more traditional xUnit-style approach with class-based test structures and explicit assertion methods (`self.assertEqual`, `self.assertTrue`, etc.). While unittest requires no additional installation and provides a solid foundation for testing, it tends to be more verbose and requires more boilerplate code. Test organization is more rigid with mandatory class inheritance from `unittest.TestCase`.

**Final Choice: Pytest** was selected for this project due to its superior developer experience and modern features. The simple assertion syntax makes tests more readable and maintainable, the automatic test discovery eliminates configuration overhead, and the fixture system provides elegant test setup management. For a project focused on demonstrating software testing best practices, pytest's clarity and expressiveness make the testing strategy more accessible and the codebase easier to understand. Additionally, pytest's compatibility with unittest means it can run unittest-style tests if needed, providing flexibility without sacrifice.

## Project Structure

```
swe-testing-assignment/
├── calculator.py           # Main calculator implementation
├── test_calculator.py      # Unit tests
├── test_integration.py     # Integration tests
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── TESTING.md             # Testing strategy documentation
└── .gitignore             # Git ignore rules
```

## Version

Current version: **v1.0.0**

## License

This project is created for educational purposes as part of the Advanced Software Engineering course.
