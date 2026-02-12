from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.add_back_pack = (By.ID,"add-to-cart-sauce-labs-backpack")
        #self.remove_button=(By.ID,"remove-sauce-labs-backpack")
        self.add_onesie_pack=(By.ID,"add-to-cart-sauce-labs-onesie")
        self.add_red_tshirt=(By.ID,"add-to-cart-test.allthethings()-t-shirt-(red)")
        self.filter_button=(By.CLASS_NAME,"product_sort_container")
        

    def add_backpack(self):
        self.driver.find_element(*self.add_back_pack).click()
    
    def add_redtshirt(self):
      self.driver.execute_script("window.scrollBy(0, 500);")
      self.driver.find_element(*self.add_red_tshirt).click()

    def filter_btn(self):
     self.filter_button = Select(self.driver.find_element(*self.filter_button))
     self.filter_button.select_by_visible_text("Price (low to high)")

    def add_onesie(self):
        self.driver.find_element(*self.add_onesie_pack).click()

    #def remove_btn(self):
     #   self.driver.find_element(*self.remove_button).click()

   