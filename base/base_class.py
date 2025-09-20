from selenium.common import TimeoutException


class Base():
    def __init__(self, driver):
        self.driver = driver

    def open_page(self, url):
        self.driver.get(url)

    def verify_element_present(self, getter):
        try:
            getter()
            return True
        except TimeoutException:
            return False