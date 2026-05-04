from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

def test_inventory_page(logged_in):
    
    inventory_page = logged_in
    assert inventory_page.is_page_loaded() is True

def test_products_displayed(logged_in):
    inventory_page = logged_in
    products = inventory_page.get_all_products()
    assert len(products) > 0

def test_add_to_cart(logged_in):
    inventory_page = logged_in
    inventory_page.add_first_product_to_cart()
    assert inventory_page.get_cart_count() == "1" 

def test_remove_from_cart(logged_in):
    inventory_page = logged_in
    inventory_page.add_first_product_to_cart()
    inventory_page.wait_for_cart_count("1")
    inventory_page.remove_product()
    inventory_page.wait_for_cart_count("0")
    assert inventory_page.get_cart_count() == "0"

def test_go_to_cart(logged_in):
    inventory_page = logged_in
    inventory_page.add_first_product_to_cart()  # now waits for badge
    assert inventory_page.get_cart_count() == "1", "Item not in cart before navigating"
    inventory_page.go_to_cart()
    assert "cart.html" in inventory_page.driver.current_url

def test_sort_products(logged_in):
    inventory_page = logged_in
    inventory_page.sort_products("za")
    products = inventory_page.get_all_products()
    names =[p.text for p in products]
    assert names == sorted(names, reverse=True), "Products are not sorted by name (Z to A)"    

def test_sort_by_price_low_to_high(logged_in):
    inventory_page = logged_in
    inventory_page.sort_products("lohi")
    prices = inventory_page.get_all_prices()
    assert prices == sorted(prices)

def test_sort_by_price_high_to_low(logged_in):
    inventory_page = logged_in
    inventory_page.sort_products("hilo")
    prices = inventory_page.get_all_prices()
    assert prices == sorted(prices, reverse=True)

    
def test_add_multiple_products_to_cart(logged_in):
    inventory_page = logged_in
    inventory_page.add_products_to_cart(3)
    assert inventory_page.get_cart_count() == "3"   