import email

from playwright.sync_api import Page, expect
import pytest
import re

from pages.registration_page import RegistrationPage
from pages.account_page import AccountPage
from utils.random_data_util import RandomDataUtil
from config import Config



def test_registration_user_in_opencart(page:Page):
    config=Config()
    page.goto(config.base_url)
    print("Ok, browser Opened successfully")

    registration_page=RegistrationPage(page)
    account_page=AccountPage(page)
    randon_data=RandomDataUtil()

    account_page.get_account_link()
    account_page.get_register_link()

    firstname=randon_data.get_first_name()
    lastname=randon_data.get_last_name()
    email=randon_data.get_email()
    telephone=randon_data.get_phone_number()
    password=randon_data.get_password()

    registration_page.set_firstname(firstname)
    registration_page.set_lastname(lastname)
    registration_page.set_email(email)
    registration_page.set_telephone(telephone)
    registration_page.set_password(password)
    registration_page.set_confirm_password(password)

    registration_page.set_privacy_policy()
    registration_page.set_continue_button()
    page.wait_for_timeout(3000)

    confirm_message=registration_page.get_success_message()
    expect(confirm_message).to_contain_text("Your Account Has Been Created!")
    print("Ok, browser Closed successfully")
    print("entering the email and password details :", email, password, telephone, firstname, lastname)









