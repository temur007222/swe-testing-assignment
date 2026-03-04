"""
Unit tests for Quick-Calc calculator application
Tests individual methods in isolation
"""

import pytest
from calculator import Calculator


class TestCalculatorUnitTests:
    """Unit tests for Calculator class methods"""

    def setup_method(self):
        """Set up a fresh calculator instance for each test"""
        self.calc = Calculator()

    def test_addition_positive_numbers(self):
        """Test addition of two positive numbers"""
        result = self.calc.add(5, 3)
        assert result == 8

    def test_subtraction_positive_numbers(self):
        """Test subtraction of two positive numbers"""
        result = self.calc.subtract(10, 4)
        assert result == 6

    def test_multiplication_positive_numbers(self):
        """Test multiplication of two positive numbers"""
        result = self.calc.multiply(6, 7)
        assert result == 42

    def test_division_positive_numbers(self):
        """Test division of two positive numbers"""
        result = self.calc.divide(20, 4)
        assert result == 5.0

    def test_division_by_zero_raises_error(self):
        """Test that division by zero raises ValueError"""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            self.calc.divide(10, 0)

    def test_addition_negative_numbers(self):
        """Test addition with negative numbers"""
        result = self.calc.add(-5, -3)
        assert result == -8

    def test_multiplication_with_decimals(self):
        """Test multiplication with decimal numbers"""
        result = self.calc.multiply(2.5, 4)
        assert result == 10.0

    def test_subtraction_negative_result(self):
        """Test subtraction resulting in negative number"""
        result = self.calc.subtract(3, 10)
        assert result == -7

    def test_division_with_decimals(self):
        """Test division resulting in decimal number"""
        result = self.calc.divide(10, 3)
        assert abs(result - 3.333333) < 0.00001

    def test_clear_resets_to_zero(self):
        """Test that clear method resets calculator to zero"""
        self.calc.current_value = 42
        self.calc.display = "42"
        result = self.calc.clear()
        assert result == 0
        assert self.calc.current_value == 0
        assert self.calc.display == "0"

    def test_addition_large_numbers(self):
        """Test addition with very large numbers"""
        result = self.calc.add(1000000, 2000000)
        assert result == 3000000

    def test_multiplication_by_zero(self):
        """Test multiplication by zero"""
        result = self.calc.multiply(42, 0)
        assert result == 0
