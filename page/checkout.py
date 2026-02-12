from selenium.webdriver.common.by import By

class checkoutpage:
    def __init__(self, driver):
        self.driver = driver
        self.checkout_button=(By.ID,"checkout")

    def checkout_btn(self):
        self.driver.find_element(*self.checkout_button).click()