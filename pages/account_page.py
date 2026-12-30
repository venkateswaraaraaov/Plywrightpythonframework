from playwright.sync_api import Page

class AccountPage:
    def __init__(self, page: Page):
        self.page = page
        self.account_link = self.page.locator("a[class=dropdown-toggle] :has-text('My Account')")
        self.register_dropdown = self.page.locator("a:has-text('Register')")
        self.login_dropdown = self.page.locator('a:has-text("Login")')
        self.error_header = self.page.locator(".alert.alert-danger.alert-dismissible")
        self.account_text_verify=self.page.locator(".dropdown-menu.dropdown-menu-right a")


    def get_account_link(self):
        try:
           self.account_link.click()
        except Exception as e:
            print(f"while clicking on the account link {e}")


    def get_register_link(self):
        try:
          self.register_dropdown.click()
        except Exception as e:
            print(f"while clicking on the register link {e}")

    def get_login_link(self):
        try:
           self.login_dropdown.click()
        except Exception as e:
            print(f"while clicking on the login link {e}")

    def get_error_header(self):
        return self.error_header

    def get_account_text_verify(self):
        return self.account_text_verify






