from pages.login_page import LoginPage
from utils.config import BASEURL, USERNAME, PASSWORD

def test_valid_login(page):
    login_page = LoginPage(page)
    login_page.navigate(BASEURL)
    login_page.login(USERNAME, PASSWORD)
    assert "inventory.html" in page.url, "Login failed, not redirected to inventory page"
