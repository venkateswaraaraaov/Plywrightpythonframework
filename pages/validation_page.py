from playwright.sync_api import Page


class ValidatePage:
    def __init__(self, page:Page):
        self.page = page
        self.firstname = self.page.locator("(//*[@class='text-danger'])[1]")
        self.LastName = self.page.locator("(//*[@class='text-danger'])[2]")
        self.email = self.page.locator("(//*[@class='text-danger'])[3]")
        self.telephone = self.page.locator("(//*[@class='text-danger'])[4]")
        self.password = self.page.locator("(//*[@class='text-danger'])[5]")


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





