from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from .base_page import BasePage

class CalculatorPage(BasePage):
    URL = "https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/"
    _FIRST_INPUT = (By.CSS_SELECTOR, "input[ng-model='a']")
    _SECOND_INPUT = (By.CSS_SELECTOR, "input[ng-model='b']")
    _OPERATION_SELECT = (By.CSS_SELECTOR, "select[ng-model='operation']")
    _INC_A_BUTTON = (By.CSS_SELECTOR, "button[ng-click='inca()']")
    _DEC_A_BUTTON = (By.CSS_SELECTOR, "button[ng-click='deca()']")
    _INC_B_BUTTON = (By.CSS_SELECTOR, "button[ng-click='incb()']")
    _DEC_B_BUTTON = (By.CSS_SELECTOR, "button[ng-click='decb()']")
    _RESULT = (By.CSS_SELECTOR, "b.result")

    def open(self):
        super().open()
        self._wait.until(lambda d: "{{" not in d.find_element(*self._RESULT).text)
        return self

    def enter_first_number(self, num):
        self._type(self._FIRST_INPUT, num)
        return self

    def enter_second_number(self, num):
        self._type(self._SECOND_INPUT, num)
        return self

    def get_first_number(self) -> str:
        return self._find(self._FIRST_INPUT).get_attribute("value")

    def get_second_number(self) -> str:
        return self._find(self._SECOND_INPUT).get_attribute("value")

    def select_operation(self, op: str):
        Select(self._find(self._OPERATION_SELECT)).select_by_value(op)
        return self

    def get_selected_operation(self) -> str:
        return Select(self._find(self._OPERATION_SELECT)).first_selected_option.get_attribute("value")

    def get_available_operations(self) -> list[str]:
        return [o.get_attribute("value") for o in Select(self._find(self._OPERATION_SELECT)).options]

    def increment_first(self, times: int = 1):
        for _ in range(times):
            self._click(self._INC_A_BUTTON)
        return self

    def decrement_first(self, times: int = 1):
        for _ in range(times):
            self._click(self._DEC_A_BUTTON)
        return self

    def increment_second(self, times: int = 1):
        for _ in range(times):
            self._click(self._INC_B_BUTTON)
        return self

    def decrement_second(self, times: int = 1):
        for _ in range(times):
            self._click(self._DEC_B_BUTTON)
        return self

    def get_expression_text(self) -> str:
        return self._find(self._RESULT).text.strip()

    def get_result(self) -> str:
        return self.get_expression_text().rsplit("=", 1)[1].strip()

    def get_result_as_number(self) -> float:
        return float(self.get_result())

    def calculate(self, a, op: str, b) -> str:
        self.enter_first_number(a)
        self.select_operation(op)
        self.enter_second_number(b)
        return self.get_result()

    def calculate_number(self, a, op: str, b) -> float:
        self.calculate(a, op, b)
        return self.get_result_as_number()
