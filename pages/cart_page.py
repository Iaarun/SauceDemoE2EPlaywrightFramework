from pages.base_page import BasePage


class CartPage(BasePage):
    # Object Repository
    CART_ITEM = ".inventory_item_name"

    def get_cart_item_name(self):
        return self.get_text(self.CART_ITEM)

