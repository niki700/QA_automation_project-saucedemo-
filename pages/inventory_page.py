import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:

    inventory_list = (By.CLASS_NAME, "inventory_item")
    inventory_items = (By.CLASS_NAME, "inventory_item_name")
    add_to_cart_buttons = (By.XPATH, "//button[contains(text(),'Add to cart')]")
    remove_buttons = (By.XPATH, "//button[contains(text(),'Remove')]")
    cart_icon = (By.CLASS_NAME, "shopping_cart_link")
    cart_badge = (By.CLASS_NAME, "shopping_cart_badge")
    sort_dropdown = (By.CLASS_NAME, "product_sort_container")
    product_prices = (By.CLASS_NAME, "inventory_item_price")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def is_page_loaded(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.inventory_list)
        ).is_displayed()

    def get_all_products(self):
        return self.driver.find_elements(*self.inventory_items)

    def add_first_product_to_cart(self):
        buttons = self.wait.until(
            EC.presence_of_all_elements_located(self.add_to_cart_buttons)
        )
        buttons[0].click()
        self.wait.until(
            EC.visibility_of_element_located(self.cart_badge)
        )

    def remove_product(self):
        buttons = self.wait.until(
            EC.presence_of_all_elements_located(self.remove_buttons)
        )
        self.driver.execute_script("arguments[0].click();", buttons[0])

    def go_to_cart(self):
        cart = self.wait.until(
            EC.element_to_be_clickable(self.cart_icon)
        )
        self.driver.execute_script("arguments[0].click();", cart)
        self.wait.until(
            EC.url_contains("cart.html")
        )

    def get_cart_count(self):
        badges = self.driver.find_elements(*self.cart_badge)
        if len(badges) > 0:
            return badges[0].text
        return "0"

    def wait_for_cart_count(self, expected_count: str):
        """Wait until cart badge shows expected count."""
        end_time = time.monotonic() + 10
        while time.monotonic() < end_time:
            badges = self.driver.find_elements(*self.cart_badge)
            if expected_count == "0":
                if len(badges) == 0 or badges[0].text == "":
                    return
            else:
                if len(badges) > 0 and badges[0].text == expected_count:
                    return
            time.sleep(0.3)
        badges = self.driver.find_elements(*self.cart_badge)
        actual = badges[0].text if badges else "no badge"
        raise Exception(f"Cart badge expected '{expected_count}' but got '{actual}' after 10 seconds")

    def sort_products(self, option_value):
        dropdown = self.wait.until(
            EC.presence_of_element_located(self.sort_dropdown)
        )
        Select(dropdown).select_by_value(option_value)

    def get_all_prices(self):
        price_elements = self.driver.find_elements(*self.product_prices)
        return [float(p.text.replace('$', '')) for p in price_elements]

    def add_products_to_cart(self, count):
        """Add 'count' number of products to cart."""
        for i in range(count):
            buttons = self.wait.until(                                        # ← inside loop
                EC.presence_of_all_elements_located(self.add_to_cart_buttons)
            )
            self.driver.execute_script("arguments[0].click();", buttons[0])  # ← inside loop
            self.wait_for_cart_count(str(i + 1))                             # ← inside loop