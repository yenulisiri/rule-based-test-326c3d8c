import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
import sys

class Calculator:
    """Calculator
    """

    def __init__(self, result: float=0.0):
        self.result = result

    def Calculator(self):
        """Calculator
        """
        # TODO: Implement method
        pass

    def add(self, a: float, b: float) -> float:
        """add method with parameters: a, b
        """
        self.result = a + b
        return self.result

    def subtract(self, a: float, b: float) -> float:
        """subtract method with parameters: a, b
        """
        self.result = a - b
        return self.result

    def multiply(self, a: float, b: float) -> float:
        """multiply method with parameters: a, b
        """
        self.result = a * b
        return self.result

    def divide(self, a: float, b: float) -> float:
        """divide method with parameters: a, b
        """
        if b == 0:
            raise ValueError("Cannot divide by zero")
        self.result = a / b
        return self.result

    def getResult(self) -> float:
        """getResult
        """
        return self.result

    def clear(self) -> None:
        """clear
        """
        self.result = 0.0


class CalculatorUI:
    """CalculatorUI
    """

    def __init__(self, calculator: Calculator=None):
        self.calculator = calculator if calculator else Calculator()

    def CalculatorUI(self):
        """CalculatorUI
        """
        # TODO: Implement method
        pass

    def start(self) -> None:
        """start
        """
        print("=== Welcome to Calculator ===")
        while True:
            try:
                self.showMenu()
                choice = input("Enter your choice (1-6): ").strip()
                
                if choice == '6':
                    print("Thank you for using Calculator!")
                    break
                elif choice == '5':
                    self.calculator.clear()
                    print("Calculator cleared!")
                elif choice in ['1', '2', '3', '4']:
                    self.performCalculation(choice)
                else:
                    print("Invalid choice! Please enter 1-6.")
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")

    def showMenu(self) -> None:
        """showMenu
        """
        print("\n--- Calculator Menu ---")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Clear")
        print("6. Exit")
        print(f"Current result: {self.calculator.getResult()}")

    def getNumberInput(self, prompt: str) -> float:
        """getNumberInput method with parameters: prompt
        """
        while True:
            try:
                value = float(input(prompt))
                return value
            except ValueError:
                print("Please enter a valid number!")

    def performCalculation(self, choice: str) -> None:
        """performCalculation method with parameters: choice
        """
        num1 = self.getNumberInput("Enter first number: ")
        num2 = self.getNumberInput("Enter second number: ")
        
        if choice == '1':
            result = self.calculator.add(num1, num2)
            print(f"{num1} + {num2} = {result}")
        elif choice == '2':
            result = self.calculator.subtract(num1, num2)
            print(f"{num1} - {num2} = {result}")
        elif choice == '3':
            result = self.calculator.multiply(num1, num2)
            print(f"{num1} * {num2} = {result}")
        elif choice == '4':
            try:
                result = self.calculator.divide(num1, num2)
                print(f"{num1} / {num2} = {result}")
            except ValueError as e:
                print(f"Error: {e}")


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_functionality(self):
        result = self.calculator.add(5, 3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_subtract_functionality(self):
        result = self.calculator.subtract(5, 3)
        self.assertEqual(result, 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_multiply_functionality(self):
        result = self.calculator.multiply(5, 3)
        self.assertEqual(result, 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_divide_functionality(self):
        result = self.calculator.divide(10, 2)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(10, 0)

    def test_get_result(self):
        self.calculator.add(5, 3)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_clear_functionality(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_initial_result_value(self):
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_init_with_initial_value(self):
        calculator = Calculator(10.0)
        self.assertEqual(calculator.getResult(), 10.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)
        self.captured_output = StringIO()
        sys.stdout = self.captured_output

    def tearDown(self):
         sys.stdout = sys.__stdout__
        

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    def test_start_addition(self, mock_input):
        self.ui.start()
        output = self.captured_output.getvalue()
        self.assertIn("5.0 + 3.0 = 8.0", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['2', '5', '3', '6'])
    def test_start_subtraction(self, mock_input):
        self.ui.start()
        output = self.captured_output.getvalue()
        self.assertIn("5.0 - 3.0 = 2.0", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['3', '5', '3', '6'])
    def test_start_multiplication(self, mock_input):
        self.ui.start()
        output = self.captured_output.getvalue()
        self.assertIn("5.0 * 3.0 = 15.0", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['4', '6', '2', '6'])
    def test_start_division(self, mock_input):
        self.ui.start()
        output = self.captured_output.getvalue()
        self.assertIn("6.0 / 2.0 = 3.0", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['4', '6', '0', '6'])
    def test_start_division_by_zero(self, mock_input):
        self.ui.start()
        output = self.captured_output.getvalue()
        self.assertIn("Error: Cannot divide by zero", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['5', '6'])
    def test_start_clear(self, mock_input):
        self.ui.calculator.add(5,5)
        self.ui.start()
        output = self.captured_output.getvalue()
        self.assertIn("Calculator cleared!", output)
        self.assertIn("Current result: 0.0", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['7', '6'])
    def test_start_invalid_choice(self, mock_input):
        self.ui.start()
        output = self.captured_output.getvalue()
        self.assertIn("Invalid choice! Please enter 1-6.", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['1', 'a', '5', '3', '6'])
    def test_start_invalid_input(self, mock_input):
        self.ui.start()
        output = self.captured_output.getvalue()
        self.assertIn("Please enter a valid number!", output)
        self.assertIn("5.0 + 3.0 = 8.0", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['6'])
    def test_start_exit(self, mock_input):
        self.ui.start()
        output = self.captured_output.getvalue()
        self.assertIn("Thank you for using Calculator!", output)
    
    @patch('builtins.input', side_effect=[KeyboardInterrupt])
    def test_start_keyboard_interrupt(self, mock_input):
        self.ui.start()
        output = self.captured_output.getvalue()
        self.assertIn("Goodbye!", output)

    def test_getNumberInput_valid_input(self):
        with patch('builtins.input', return_value='42'):
            result = self.ui.getNumberInput("Enter a number: ")
            self.assertEqual(result, 42.0)

    def test_getNumberInput_invalid_input_then_valid(self):
        with patch('builtins.input', side_effect=['invalid', '42']):
            with patch('sys.stdout', new_callable=StringIO) as stdout:
                result = self.ui.getNumberInput("Enter a number: ")
                self.assertEqual(result, 42.0)
                self.assertIn("Please enter a valid number!", stdout.getvalue())

if __name__ == '__main__':
    unittest.main()