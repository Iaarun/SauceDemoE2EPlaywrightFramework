from pages.base_page import BasePage


class LoginPage(BasePage):
    #Object Repository
    USERNAME_INPUT = "input[name='user-name']"
    PASSWORD_INPUT = "input[name='password']"
    LOGIN_BUTTON = "input[name='login-button']"

    def login(self, username, password):
        self.fill(self.USERNAME_INPUT, username)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
