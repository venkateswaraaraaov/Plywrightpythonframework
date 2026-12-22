from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page :Page):
        self.page = page
        self.txt_email = self.page.locator("#input-email")
        self.txt_password = self.page.locator("#input-password")
        self.login_button = self.page.locator('input[value="Login"]')
        self.my_account_header = self.page.locator('h2:has-text("My Account")')


    def set_email(self, email):
        try:
           self.txt_email.fill(email)
        except Exception as e:
            print(f"while filling the email {e}")


    def set_password(self, password):
        try:
           self.txt_password.fill(password)
        except Exception as e:
            print(f"while filling the password {e}")


    def button(self):
        try:
           self.login_button.click()
        except Exception as e:
            print(f"while clicking the login button")


    def verify_header(self):
        return self.my_account_header




