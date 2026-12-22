from playwright.sync_api import Page, expect
import pytest

from pages.login_page import LoginPage
from pages.account_page import AccountPage
from config import Config

def test_invalid_user_and_password_in_opencart(page: Page):
    config = Config()
    page.goto(config.base_url)

    login_page=LoginPage(page)
    account_page=AccountPage(page)

    account_page.get_account_link()
    account_page.get_login_link()

    login_page.set_email(config.invalid_email)
    login_page.set_password(config.invalid_password)
    login_page.button()
    error_message=account_page.get_error_header()
    if error_message:
        expect(error_message).to_contain_text(
            "Your account has exceeded allowed number of login attempts. Please try again in 1 hour.")
    else:
        expect(error_message).to_contain_text(" Warning: No match for E-Mail Address and/or Password.")



