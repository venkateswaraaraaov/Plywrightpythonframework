from playwright.sync_api import Page, expect


from pages.account_page import AccountPage
from pages.login_page import LoginPage
from config import Config
from pages.logout_page import Logout


def test_logout_001_opencart(page:Page):
    account_page=AccountPage(page)
    login_page=LoginPage(page)
    config_page=Config()
    logout=Logout(page)

    page.goto(config_page.base_url)
    account_page.get_account_link()
    account_page.get_login_link()
    login_page.set_email(config_page.email)
    login_page.set_password(config_page.password)
    login_page.button()

    account_page.get_account_link()
    logout.get_logout()
    success_logout=logout.get_logout_message()
    expect(success_logout).to_contain_text("You have been logged off your account. It is now safe to leave the computer.")
















