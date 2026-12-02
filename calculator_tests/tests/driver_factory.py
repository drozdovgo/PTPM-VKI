import os
from selenium import webdriver

def create_driver():
    browser = os.getenv("BROWSER", "edge").lower()
    headless = os.getenv("HEADLESS", "0") == "1"

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,800")
        return webdriver.Chrome(options=options)

    if browser == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        return webdriver.Firefox(options=options)

    if browser == "edge":
        options = webdriver.EdgeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,800")
        return webdriver.Edge(options=options)

    raise ValueError(f"Неизвестный браузер: {browser}")
