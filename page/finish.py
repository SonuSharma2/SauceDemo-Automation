from selenium.webdriver.common.by import By

class finishpage:
    def __init__(self, driver):
        self.driver= driver
        self.finish_button=By.ID,"finish"
    
    def finish_btn(self):
        self.driver.execute_script("window.scrollBy(0, 500);")
        self.driver.find_element(*self.finish_button).click()
    