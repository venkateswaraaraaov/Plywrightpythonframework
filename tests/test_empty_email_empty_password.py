from playwright.sync_api import Page, expect
import pytest
import time

from pages.login_page import LoginPage
from pages.account_page import AccountPage
from config import Config

def test_empty_email_empty_password_opencart(page:Page):
    login_page=LoginPage(page)
    account_page=AccountPage(page)
    config_page=Config()
    page.goto(config_page.base_url)

    account_page.get_account_link()
    account_page.get_login_link()

    login_page.set_email(config_page.emptyemail)

    login_page.set_password(config_page.emptypassword)

    login_page.button()

    error_message=account_page.get_error_header()
    expect(error_message).to_contain_text("Warning: Your account has exceeded allowed number of login attempts. Please try again in 1 hour.")
