from selenium.webdriver.common.by import By
from pages.login_page import LoginPage


def test_valid_login(driver):
    driver.get("https://www.saucedemo.com/")
    login_page = LoginPage(driver)
    login_page.login("standard_user", "secret_sauce")

    assert driver.current_url == "https://www.saucedemo.com/inventory.html"


def test_invalid_login(driver):
    driver.get("https://www.saucedemo.com/")
    login_page = LoginPage(driver)
    login_page.login("invalid_user", "invalid_password")

    error_message = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    assert "Username and password do not match" in error_message


def test_empty_login(driver):
    driver.get("https://www.saucedemo.com/")
    login_page = LoginPage(driver)
    login_page.login("", "")

    error_message = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    assert "Username is required" in error_message


def test_locked_user_login(driver):
    driver.get("https://www.saucedemo.com/")
    login_page = LoginPage(driver)
    login_page.login("locked_out_user", "secret_sauce")

    error_message = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text

    assert "locked out" in error_message

def test_problem_user_login(driver):
    driver.get("https://www.saucedemo.com/")
    login_page = LoginPage(driver)
    login_page.login("problem_user", "secret_sauce")

    assert "inventory.html" in driver.current_url

def test_correct_password_wrong_username(driver):
    driver.get("https://www.saucedemo.com/")
    login_page = LoginPage(driver)
    login_page.login("wrong_username", "secret_sauce")
    error_message = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text

    assert "Username and password do not match" in error_message

def test_correct_username_wrong_password(driver):
    driver.get("https://www.saucedemo.com/")
    login_page = LoginPage(driver)
    login_page.login("standard_user", "wrong_password")
    error_message = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text

    assert "Username and password do not match" in error_message    

def test_case_sensitivity(driver):
    driver.get("https://www.saucedemo.com/")
    login_page = LoginPage(driver)
    login_page.login("STANDARD_USER", "SECRET_SAUCE")
    error_message = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text

    assert "Username and password do not match" in error_message

def test_special_character_username(driver):
    driver.get("https://www.saucedemo.com/")
    login_page = LoginPage(driver)
    login_page.login("standard_user!", "secret_sauce")
    error_message = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    assert "Username and password do not match" in error_message

def test_special_character_password(driver):
    driver.get("https://www.saucedemo.com/")
    login_page = LoginPage(driver)
    login_page.login("standard_user", "secret_sauce!")
    error_message = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    assert "Username and password do not match" in error_message

def test_sql_injection_attempt(driver):
    driver.get("https://www.saucedemo.com/")
    login_page = LoginPage(driver)
    login_page.login("standard_user' OR '1'='1", "secret_sauce")
    error_message = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text    
    assert "Username and password do not match" in error_message

def test_username_with_spaces(driver):
    driver.get("https://www.saucedemo.com/")
    login_page = LoginPage(driver)
    login_page.login(" standard_user ", "secret_sauce")
    error_message = driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text    
    assert "Username and password do not match" in error_message