from typing import cast

from playwright.sync_api import Page


class ValidatePage:
    def __init__(self, page:Page):
        self.page = page
        self.firstname = self.page.locator("(//*[@class='text-danger'])[1]")
        self.LastName = self.page.locator("(//*[@class='text-danger'])[2]")
        self.email = self.page.locator("(//*[@class='text-danger'])[3]")
        self.telephone = self.page.locator("(//*[@class='text-danger'])[4]")
        self.password = self.page.locator("(//*[@class='text-danger'])[5]")
        self.continue_after_login = self.page.locator("a:has-text('Continue')")
        self.subscribe =self.page.locator("a:has-text('Subscribe / unsubscribe to newsletter')")
        self.default_radio=self.page.locator("input[value='0']")
        self.register_inside=self.page.locator("div[class='list-group'] a:nth-child(2)")



    def valida_firstname(self):
        return self.firstname

    def valida_lastname(self):
        return self.LastName

    def valida_email(self):
        return self.email

    def valida_telephone(self):
        return self.telephone

    def valida_password(self):
        return self.password

    def valida_continue_after_login(self):
        self.continue_after_login.click()

    def validate_subscribe(self):
        self.subscribe.click()

    def validate_default_radio(self):
        return self.default_radio

    def validate_register_inside(self):
        self.register_inside.click()










