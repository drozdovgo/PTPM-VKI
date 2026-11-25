import unittest
from pages import CalculatorPage
from tests.driver_factory import create_driver

INVALID_RESULT = "null"

class CalculatorTestCase(unittest.TestCase):
    def setUp(self):
        self.driver = create_driver()
        self.page = CalculatorPage(self.driver).open()

    def tearDown(self):
        self.driver.quit()


class TestInitialState(CalculatorTestCase):
    def test_default_values(self):
        self.assertEqual(self.page.get_first_number(), "0")
        self.assertEqual(self.page.get_second_number(), "0")
        self.assertEqual(self.page.get_selected_operation(), "+")
        self.assertEqual(self.page.get_expression_text(), "0 + 0 = 0")

    def test_available_operations(self):
        self.assertEqual(self.page.get_available_operations(), ["+", "-", "*", "/"])


class TestAddition(CalculatorTestCase):
    def test_add_positive_numbers(self):
        self.assertEqual(self.page.calculate(10, "+", 5), "15")

    def test_add_negative_numbers(self):
        self.assertEqual(self.page.calculate(-7, "+", -3), "-10")

    def test_add_decimals(self):
        self.assertEqual(self.page.calculate(1.5, "+", 2.25), "3.75")

    def test_add_float_precision(self):
        self.assertAlmostEqual(self.page.calculate_number(0.1, "+", 0.2), 0.3)

    def test_expression_is_displayed(self):
        self.page.calculate(2, "+", 3)
        self.assertEqual(self.page.get_expression_text(), "2 + 3 = 5")


class TestSubtraction(CalculatorTestCase):
    def test_subtract_positive_result(self):
        self.assertEqual(self.page.calculate(10, "-", 4), "6")

    def test_subtract_negative_result(self):
        self.assertEqual(self.page.calculate(5, "-", 8), "-3")

    def test_subtract_negative_operand(self):
        self.assertEqual(self.page.calculate(5, "-", -5), "10")


class TestMultiplication(CalculatorTestCase):
    def test_multiply_positive_numbers(self):
        self.assertEqual(self.page.calculate(6, "*", 7), "42")

    def test_multiply_by_negative(self):
        self.assertEqual(self.page.calculate(6, "*", -7), "-42")

    def test_multiply_by_zero(self):
        self.assertEqual(self.page.calculate(12345, "*", 0), "0")

    def test_multiply_by_fraction(self):
        self.assertEqual(self.page.calculate(2, "*", 0.5), "1")


class TestDivision(CalculatorTestCase):
    def test_divide_evenly(self):
        self.assertEqual(self.page.calculate(20, "/", 4), "5")

    def test_divide_with_fraction_result(self):
        self.assertEqual(self.page.calculate(7, "/", 2), "3.5")

    def test_divide_negative(self):
        self.assertEqual(self.page.calculate(-9, "/", 3), "-3")

    def test_divide_zero_by_number(self):
        self.assertEqual(self.page.calculate(0, "/", 5), "0")

    def test_divide_by_zero(self):
        self.assertEqual(self.page.calculate(5, "/", 0), INVALID_RESULT)

    def test_divide_negative_by_zero(self):
        self.assertEqual(self.page.calculate(-5, "/", 0), INVALID_RESULT)

    def test_divide_zero_by_zero(self):
        self.assertEqual(self.page.calculate(0, "/", 0), INVALID_RESULT)


class TestPower(CalculatorTestCase):
    def test_power_operation_is_not_offered(self):
        self.assertNotIn("**", self.page.get_available_operations())

    def test_power(self):
        if "**" not in self.page.get_available_operations():
            self.skipTest("Приложение не поддерживает операцию '**'")
        self.assertEqual(self.page.calculate(2, "**", 10), "1024")


class TestBoundaryValues(CalculatorTestCase):
    def test_empty_inputs_are_treated_as_zero(self):
        self.page.enter_first_number("").enter_second_number("")
        self.assertEqual(self.page.get_expression_text(), "0 + 0 = 0")

    def test_max_safe_integer(self):
        self.assertEqual(self.page.calculate(9007199254740991, "+", 0), "9007199254740991")

    def test_precision_lost_above_max_safe_integer(self):
        self.assertEqual(self.page.calculate(9007199254740993, "+", 0), "9007199254740992")

    def test_very_large_number_exponential_form(self):
        self.assertEqual(self.page.calculate("1e21", "+", 0), "1e+21")

    def test_scientific_notation_input(self):
        self.assertEqual(self.page.calculate("1e3", "*", 2), "2000")

    def test_non_numeric_input(self):
        self.assertEqual(self.page.calculate("abc", "+", 1), INVALID_RESULT)

    def test_change_operation_recalculates(self):
        self.page.calculate(8, "+", 2)
        expected = {"+": "10", "-": "6", "*": "16", "/": "4"}
        for op, result in expected.items():
            with self.subTest(operation=op):
                self.page.select_operation(op)
                self.assertEqual(self.page.get_result(), result)


class TestIncrementDecrementButtons(CalculatorTestCase):
    def test_increment_first(self):
        self.page.enter_first_number(3).increment_first(2)
        self.assertEqual(self.page.get_first_number(), "5")
        self.assertEqual(self.page.get_result(), "5")

    def test_decrement_first_below_zero(self):
        self.page.decrement_first(3)
        self.assertEqual(self.page.get_first_number(), "-3")
        self.assertEqual(self.page.get_result(), "-3")

    def test_increment_second(self):
        self.page.enter_first_number(10).increment_second(4)
        self.assertEqual(self.page.get_second_number(), "4")
        self.assertEqual(self.page.get_result(), "14")

    def test_decrement_second(self):
        self.page.enter_second_number(10).select_operation("*").decrement_second()
        self.assertEqual(self.page.get_second_number(), "9")
        self.assertEqual(self.page.get_result(), "0")

    def test_increment_then_decrement_returns_to_start(self):
        self.page.enter_first_number(7).increment_first(3).decrement_first(3)
        self.assertEqual(self.page.get_first_number(), "7")


if __name__ == "__main__":
    unittest.main()
