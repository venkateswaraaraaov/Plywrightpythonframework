from playwright.sync_api import Page, expect

class Logout:
    def __init__(self, page):
        self.page = page
        self.logout=self.page.locator("ul[class='dropdown-menu dropdown-menu-right'] a:has-text('Logout')")
        self.logout_text_message=self.page.locator("p:has-text('You have been logged off your account. It is now safe to leave the computer.')")


    def get_logout(self):
        self.logout.click()

    def get_logout_message(self):
        return self.logout_text_message
