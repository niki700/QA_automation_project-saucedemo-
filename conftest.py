import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

from pages.inventory_page import InventoryPage

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")  
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)
    yield driver
    driver.quit()

@pytest.fixture
def login_page(driver):
    driver.get("https://www.saucedemo.com/")
    from pages.login_page import LoginPage
    return LoginPage(driver)

@pytest.fixture
def logged_in(driver, login_page):
    login_page.login("standard_user", "secret_sauce")
    return InventoryPage(driver)