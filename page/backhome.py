from selenium.webdriver.common.by import By

class backhomepage:
    def __init__(self, driver):
      self.driver = driver
      self.back_home=By.ID,"back-to-products"

    def back_home_btn(self):
        self.driver.find_element(*self.back_home).click()