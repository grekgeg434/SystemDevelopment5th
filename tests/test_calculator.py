"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        # Arrange
        calc = Calculator()
        a = 10
        b = 3
        expected = 7

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected


class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        # Arrange
        calc = Calculator()
        a = 4
        b = 5
        expected = 20

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected


class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        # Arrange
        calc = Calculator()
        a = 10
        b = 2
        expected = 5.0

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected

    def test_divide_by_zero_raises_value_error(self):
        """Test that dividing by zero raises ValueError."""
        # Arrange
        calc = Calculator()
        a = 10
        b = 0

        # Act & Assert
        with pytest.raises(ValueError, match="^Cannot divide by zero$"):
            calc.divide(a, b)


class TestInputValidation:
    """Tests for the input range check."""

    def test_value_above_max_raises_invalid_input_exception(self):
        """Test that a value above 1,000,000 raises InvalidInputException."""
        # Arrange
        calc = Calculator()
        a = 1000001
        b = 1

        # Act & Assert
        with pytest.raises(InvalidInputException, match="outside the valid range"):
            calc.add(a, b)

    def test_value_below_min_raises_invalid_input_exception(self):
        """Test that a value below -1,000,000 raises InvalidInputException."""
        # Arrange
        calc = Calculator()
        a = -1000001
        b = 1

        # Act & Assert
        with pytest.raises(InvalidInputException, match="outside the valid range"):
            calc.add(a, b)

    def test_max_value_is_accepted(self):
        """Test that exactly 1,000,000 is accepted."""
        # Arrange
        calc = Calculator()
        a = 1000000
        b = 0
        expected = 1000000

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_min_value_is_accepted(self):
        """Test that exactly -1,000,000 is accepted."""
        # Arrange
        calc = Calculator()
        a = -1000000
        b = 0
        expected = -1000000

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_second_argument_above_max_raises_invalid_input_exception(self):
        """Test that add checks the second argument too."""
        # Arrange
        calc = Calculator()
        a = 1
        b = 1000001

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.add(a, b)

    def test_subtract_second_argument_below_min_raises_invalid_input_exception(self):
        """Test that subtract checks the second argument too."""
        # Arrange
        calc = Calculator()
        a = 1
        b = -1000001

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.subtract(a, b)
