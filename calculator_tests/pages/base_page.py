from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class BasePage:
    URL = ""
    DEFAULT_TIMEOUT = 10

    def __init__(self, driver: WebDriver, timeout: int = DEFAULT_TIMEOUT):
        self._driver = driver
        self._wait = WebDriverWait(driver, timeout)

    def open(self):
        self._driver.get(self.URL)
        return self

    def _find(self, locator) -> WebElement:
        return self._wait.until(EC.visibility_of_element_located(locator))

    def _find_all(self, locator) -> list[WebElement]:
        return self._wait.until(EC.presence_of_all_elements_located(locator))

    def _click(self, locator):
        self._wait.until(EC.element_to_be_clickable(locator)).click()

    def _type(self, locator, text):
        element = self._find(locator)
        element.send_keys(Keys.CONTROL, "a")
        element.send_keys(Keys.BACKSPACE)
        if text != "":
            element.send_keys(str(text))
