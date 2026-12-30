from playwright.sync_api import Page, expect


from pages.account_page import AccountPage
from pages.login_page import LoginPage
from config import Config
from pages.logout_page import Logout

def test_logout_004(page: Page):
    account_page=AccountPage(page)
    login_page=LoginPage(page)
    config_page=Config()
    logout_page=Logout(page)

    page.goto(config_page.base_url)
    account_page.get_account_link()
    account_page.get_login_link()

    login_page.set_email(config_page.email)
    login_page.set_password(config_page.password)
    login_page.button()

    logout_page.get_right_side_logout()
    page.wait_for_timeout(2000)
    page.go_back()
    page.wait_for_timeout(2000)
    page.go_forward()
    page.wait_for_timeout(2000)
    page.reload()
    page.wait_for_timeout(2000)


