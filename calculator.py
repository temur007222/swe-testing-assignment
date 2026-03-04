"""
Quick-Calc: A simple calculator application
Supports basic arithmetic operations: addition, subtraction, multiplication, division
"""


class Calculator:
    """Calculator class implementing basic arithmetic operations"""

    def __init__(self):
        """Initialize calculator with zero state"""
        self.current_value = 0
        self.display = "0"

    def add(self, a, b):
        """
        Add two numbers

        Args:
            a: First number
            b: Second number

        Returns:
            Sum of a and b
        """
        return a + b

    def subtract(self, a, b):
        """
        Subtract b from a

        Args:
            a: First number
            b: Second number

        Returns:
            Difference of a and b
        """
        return a - b

    def multiply(self, a, b):
        """
        Multiply two numbers

        Args:
            a: First number
            b: Second number

        Returns:
            Product of a and b
        """
        return a * b

    def divide(self, a, b):
        """
        Divide a by b

        Args:
            a: Dividend
            b: Divisor

        Returns:
            Quotient of a and b

        Raises:
            ValueError: If b is zero
        """
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

    def clear(self):
        """Reset calculator to initial state"""
        self.current_value = 0
        self.display = "0"
        return self.current_value

    def calculate(self, num1, operation, num2):
        """
        Perform calculation based on operation

        Args:
            num1: First operand
            operation: Operation symbol (+, -, *, /)
            num2: Second operand

        Returns:
            Result of the calculation
        """
        if operation == '+':
            result = self.add(num1, num2)
        elif operation == '-':
            result = self.subtract(num1, num2)
        elif operation == '*':
            result = self.multiply(num1, num2)
        elif operation == '/':
            result = self.divide(num1, num2)
        else:
            raise ValueError(f"Unknown operation: {operation}")

        self.current_value = result
        self.display = str(result)
        return result


def main():
    """Simple command-line interface for the calculator"""
    calc = Calculator()

    print("Quick-Calc - Simple Calculator")
    print("Operations: +, -, *, /")
    print("Commands: 'c' to clear, 'q' to quit")
    print()

    while True:
        try:
            user_input = input("Enter calculation (e.g., 5 + 3): ").strip().lower()

            if user_input == 'q':
                print("Goodbye!")
                break

            if user_input == 'c':
                calc.clear()
                print(f"Display: {calc.display}")
                continue

            # Parse input
            parts = user_input.split()
            if len(parts) != 3:
                print("Invalid format. Use: number operator number")
                continue

            num1 = float(parts[0])
            operation = parts[1]
            num2 = float(parts[2])

            result = calc.calculate(num1, operation, num2)
            print(f"Result: {result}")

        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()
