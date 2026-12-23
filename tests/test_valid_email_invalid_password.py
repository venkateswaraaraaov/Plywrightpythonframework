from playwright.sync_api import Page, expect
import pytest
from pages.login_page import LoginPage
from pages.account_page import AccountPage
from config import Config

def test_valid_email_invalid_password_opencart(page: Page):
    login_page=LoginPage(page)
    account_page=AccountPage(page)
    config=Config()

    page.goto(config.base_url)

    account_page.get_account_link()
    account_page.get_login_link()

    login_page.set_email(config.email)
    login_page.set_password(config.invalid_password)
    login_page.button()

    exp_message=account_page.get_error_header()
    if exp_message:
        expect(exp_message).to_contain_text("Warning: No match for E-Mail Address and/or Password.")
    else:
         expect(exp_message).to_contain_text("Your account has exceeded allowed number of login attempts. Please try again in 1 hour.")







