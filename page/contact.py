from selenium.webdriver.common.by import By

class contactpage():
    def __init__(self, driver):
        self.driver = driver
        self.first_name=(By.ID,"first-name")
        self.last_name=(By.ID,"last-name")
        self.zip_code=(By.ID,"postal-code")
        self.continue_button=(By.ID,"continue")
    
    def enter_first_name(self,firstname):
        self.driver.find_element(*self.first_name).send_keys(firstname)

    def enter_last_name(self,lastname):
        self.driver.find_element(*self.last_name).send_keys(lastname)

    def enter_zip_code(self,zipcode):
        self.driver.find_element(*self.zip_code).send_keys(zipcode)

    def click_continue(self):
        self.driver.find_element(*self.continue_button).click()