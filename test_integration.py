"""
Integration tests for Quick-Calc calculator application
Tests interaction between UI layer and calculation logic
"""

import pytest
from calculator import Calculator


class TestCalculatorIntegration:
    """Integration tests for full calculator workflow"""

    def setup_method(self):
        """Set up a fresh calculator instance for each test"""
        self.calc = Calculator()

    def test_full_calculation_workflow_addition(self):
        """
        Test complete user workflow: enter number, operation, number, get result
        Simulates user entering "5 + 3 =" and verifying result is 8
        """
        # User enters first number
        num1 = 5
        # User selects operation
        operation = '+'
        # User enters second number
        num2 = 3

        # System performs calculation
        result = self.calc.calculate(num1, operation, num2)

        # Verify result is correct
        assert result == 8
        # Verify display is updated
        assert self.calc.display == "8"
        # Verify internal state is updated
        assert self.calc.current_value == 8

    def test_clear_after_calculation_resets_display(self):
        """
        Test that pressing Clear after a calculation resets display to "0"
        Simulates: perform calculation, then press Clear button
        """
        # User performs a calculation
        self.calc.calculate(15, '*', 3)
        assert self.calc.display == "45"

        # User presses Clear button
        self.calc.clear()

        # Verify display is reset to "0"
        assert self.calc.display == "0"
        assert self.calc.current_value == 0

    def test_sequential_calculations(self):
        """
        Test multiple calculations in sequence
        Simulates: 10 - 3 = 7, then 7 * 2 = 14
        """
        # First calculation
        result1 = self.calc.calculate(10, '-', 3)
        assert result1 == 7
        assert self.calc.current_value == 7

        # Second calculation using previous result
        result2 = self.calc.calculate(self.calc.current_value, '*', 2)
        assert result2 == 14
        assert self.calc.current_value == 14

    def test_division_by_zero_error_handling(self):
        """
        Test that division by zero is handled gracefully in full workflow
        Simulates user attempting to divide by zero
        """
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            self.calc.calculate(10, '/', 0)

        # Verify calculator state is preserved after error
        assert self.calc.current_value == 0
