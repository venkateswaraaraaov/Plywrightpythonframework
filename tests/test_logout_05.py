from playwright.sync_api import Page, expect


from pages.account_page import AccountPage
from config import Config

def test_logout_005(page:Page):
    account_page=AccountPage(page)
    config=Config()

    page.goto(config.base_url)
    account_page.get_account_link()

    text_verification=account_page.get_account_text_verify()
    for text in text_verification.all():
        if text != "logout":
            print(text.inner_text())









