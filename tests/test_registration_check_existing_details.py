from playwright.sync_api import Page, expect
import pytest
import re

from pages.registration_page import RegistrationPage
from pages.account_page import AccountPage
from config import Config


def test_registration_existing_user(page:Page):
    config = Config()
    page.goto(config.base_url)
    print("Ok, browser Opened successfully")

    registration_page = RegistrationPage(page)
    account_page = AccountPage(page)


    account_page.get_account_link()
    account_page.get_register_link()


    registration_page.set_firstname(config.FirstName)
    registration_page.set_lastname(config.LastName)
    registration_page.set_email(config.email)
    registration_page.set_telephone(config.TelephoneNumber)
    registration_page.set_password(config.password)
    registration_page.set_confirm_password(config.password)

    registration_page.set_privacy_policy()
    registration_page.set_continue_button()
    page.wait_for_timeout(3000)

    registration_page.get_newsletter()

    confirm_message = account_page.get_error_header()
    expect(confirm_message).to_contain_text(" Warning: E-Mail Address is already registered!")
    print("Ok, browser Closed successfully")





