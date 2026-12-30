from time import time

from playwright.sync_api import Page, expect

from pages.account_page import AccountPage
from pages.login_page import LoginPage
from config import Config

def test_logout_page_003_opencart(page: Page):
    account_page=AccountPage(page)
    login_page=LoginPage(page)
    config_page=Config()
    page.goto(config_page.base_url)
    account_page.get_account_link()
    account_page.get_login_link()
    login_page.set_email(config_page.email)
    login_page.set_password(config_page.password)
    login_page.button()
    page.close()











