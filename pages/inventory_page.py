from pages.base_page import BasePage


class InventoryPage(BasePage):
    # Object Repository
    INVENTORY_HEADER = "h1"
    ADD_TO_CART_BAGPACK ="#add-to-cart-sauce-labs-backpack"
    CART_ICON = ".shopping_cart_link"

    def get_inventory_header(self):
        return self.get_text(self.INVENTORY_HEADER)

    def add_bagpack_to_cart(self):
        self.click(self.ADD_TO_CART_BAGPACK)

    def go_to_cart(self):
        self.click(self.CART_ICON)
