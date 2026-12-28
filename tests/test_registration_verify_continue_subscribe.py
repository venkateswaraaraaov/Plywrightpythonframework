from playwright.sync_api import Page, expect
import pytest
import time

from pages.registration_page import RegistrationPage
from pages.account_page import AccountPage
from config import Config
from utils.random_data_util import RandomDataUtil
from pages.validation_page import ValidatePage

def test_registration_verify_continue_subscribe_validation(page: Page):
    config=Config()
    page.goto(config.base_url)

    registration_page=RegistrationPage(page)
    account_page=AccountPage(page)
    random_data=RandomDataUtil()
    validate_date=ValidatePage(page)

    account_page.get_account_link()
    account_page.get_register_link()

    firstname=random_data.get_first_name()
    lastname=random_data.get_last_name()
    email=random_data.get_email()
    password=random_data.get_password()
    telephone=random_data.get_phone_number()

    registration_page.set_firstname(firstname)
    registration_page.set_lastname(lastname)
    registration_page.set_email(email)
    registration_page.set_telephone(telephone)
    registration_page.set_password(password)
    registration_page.set_confirm_password(password)

    registration_page.set_privacy_policy()
    registration_page.set_continue_button()
    page.wait_for_timeout(3000)

    confirm_message = registration_page.get_success_message()
    expect(confirm_message).to_contain_text("Your Account Has Been Created!")
    page.wait_for_timeout(3000)

    validate_date.valida_continue_after_login()
    validate_date.validate_subscribe()
    check_radio=validate_date.validate_default_radio()
    expect(check_radio).to_be_checked()
    page.close()
    print("Ok, browser Closed successfully")

    












