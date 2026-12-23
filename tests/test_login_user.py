from playwright.sync_api import Playwright, Page, expect
import pytest

from pages.login_page import LoginPage
from pages.account_page import AccountPage
from config import Config


def test_login_user(page: Page):
    config=Config()
    page.goto(config.base_url)

    logig_page=LoginPage(page)
    account_page=AccountPage(page)

    account_page.get_account_link()
    account_page.get_login_link()

    logig_page.set_email(config.email)
    logig_page.set_password(config.password)
    logig_page.button()
    textverify=logig_page.verify_header()
    if textverify:
        expect(textverify).to_contain_text("My Account")
    else:
        error=account_page.get_error_header()
        if error:
          expect(error).to_contain_text("Your account has exceeded allowed number of login attempts. Please try again in 1 hour.")











