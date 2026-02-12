from selenium.webdriver.common.by import By


class cartpage:
    def __init__(self, driver):
        self.driver = driver
        self.cart_button=(By.CLASS_NAME,"shopping_cart_link")
    
    def cart_btn(self):
        self.driver.find_element(*self.cart_button).click()