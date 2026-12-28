from playwright.sync_api import Page, expect
import pytest
import time

from pages.registration_page import RegistrationPage
from pages.account_page import AccountPage
from config import Config
from pages.validation_page import ValidatePage

def test_registration_click_continue_button(page:Page):

    config=Config()
    account_page = AccountPage(page)
    registration_page = RegistrationPage(page)
    validate_page=ValidatePage(page)
    page.goto(config.base_url)

    account_page.get_account_link()
    account_page.get_register_link()

    registration_page.set_privacy_policy()
    time.sleep(2)
    registration_page.set_continue_button()
    time.sleep(2)

    firstname_error=validate_page.valida_firstname()
    expect(firstname_error).to_contain_text("First Name must be between 1 and 32 characters!")

    lastname_error=validate_page.valida_lastname()
    expect(lastname_error).to_contain_text("Last Name must be between 1 and 32 characters!")

    email_error=validate_page.valida_email()
    expect(email_error).to_contain_text("E-Mail Address does not appear to be valid!")


    telephone_error=validate_page.valida_telephone()
    expect(telephone_error).to_contain_text("Telephone must be between 3 and 32 characters!")


    password_error=validate_page.valida_password()
    expect(password_error).to_contain_text("Password must be between 4 and 20 characters!")

    page.close()










