import time
from playwright.sync_api import Page, expect
import pytest

from pages.account_page import AccountPage
from config import Config
from pages.validation_page import ValidatePage


def test_registration_verify_continue_from_account_opencart(page:Page):
    account_page=AccountPage(page)
    config=Config()
    validate_page=ValidatePage(page)

    page.goto(config.base_url)

    account_page.get_account_link()
    account_page.get_register_link()

    validate_page.validate_register_inside()

    page.close()











