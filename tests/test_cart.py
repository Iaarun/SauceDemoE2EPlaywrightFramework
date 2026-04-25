from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from utils.config import BASEURL, USERNAME, PASSWORD

def test_product_add_to_cart(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)

    login_page.navigate(BASEURL)
    login_page.login(USERNAME, PASSWORD)
    inventory_page.add_bagpack_to_cart()
    inventory_page.go_to_cart()
    cart_item_name = cart_page.get_cart_item_name()
    assert cart_item_name == "Sauce Labs Backpack123", f"Expected 'Sauce Labs Backpack' in cart, but got '{cart_item_name}'"
