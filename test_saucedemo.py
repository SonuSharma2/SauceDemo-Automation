import time
import pytest
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium import webdriver
from page.finish import finishpage
from page.backhome import backhomepage
from page.cart import cartpage
from page.contact import contactpage
from page.checkout import checkoutpage
from page.homepage import HomePage
from page.login import loginpage

@pytest.fixture()
def driver():
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    yield driver
    driver.quit()
    
"""@pytest.mark.parametrize("username, password", [
    ("admin_user", "secrett_sauce"),
    ("problem_user", "secrett_sauce"),
    ("standard_user", "secret_sauce"),
])
def test_login(driver, username, password):
    login = loginpage(driver)
    login.open_page("https://www.saucedemo.com/")
    driver.maximize_window()
    
    login.enter_username(username)
    time.sleep(2)

    login.enter_password(password)
    time.sleep(2)

    login.click_login()
    time.sleep(4)

    assert "inventory" in driver.current_url"""

def test_homepage(driver):
    login_page = loginpage(driver)
    login_page.open_page("http://saucedemo.com/")
    driver.maximize_window()
    time.sleep(3)

    login_page.enter_username("standard_user")
    time.sleep(2)

    login_page.enter_password("secret_sauce")
    time.sleep(2)

    login_page.click_login()
    time.sleep(4)
    assert "inventory" in driver.current_url

    homepage = HomePage(driver)
    homepage.add_backpack() 
    time.sleep(3)

    homepage.add_redtshirt()
    time.sleep(3)

    homepage.filter_btn()
    time.sleep(3)

    homepage.add_onesie()
    time.sleep(3)

    cart=cartpage(driver)
    cart.cart_btn()
    time.sleep(3)

    checkout=checkoutpage(driver)
    checkout.checkout_btn()
    time.sleep(3)

    contact_page=contactpage(driver)
    contact_page.enter_first_name("standard")
    time.sleep(2)

    contact_page.enter_last_name("user")
    time.sleep(2)

    contact_page.enter_zip_code("12345")
    time.sleep(2)

    contact_page.click_continue()
    time.sleep(3) 
    
    finish_page=finishpage(driver)
    finish_page.finish_btn()
    time.sleep(5)
   
    back_homepage=backhomepage(driver)
    back_homepage.back_home_btn()
    time.sleep(3)


    #homepage.remove_btn()
    #time.sleep(3)

   


