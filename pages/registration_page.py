from playwright.sync_api import Page

class RegistrationPage:
    def __init__(self, page:Page):
        self.page = page
        self.firstname=self.page.locator("#input-firstname")
        self.lastname=self.page.locator("#input-lastname")
        self.email=self.page.locator("#input-email")
        self.telephone=self.page.locator("#input-telephone")
        self.password=self.page.locator("#input-password")
        self.confirm_password=self.page.locator("#input-confirm")
        self.privacy_policy=self.page.locator("input[name='agree']")
        self.continue_button=self.page.locator('input[value="Continue"]')
        self.success_message=self.page.locator('h1:has-text("Your Account Has Been Created!")')
        self.newsletter=self.page.locator("(//input[@type='radio'])[2]")

    def set_firstname(self, firstname):
        try:
           self.firstname.fill(firstname)
        except Exception as e:
            print(f" while entering the first name {e}")

    def set_lastname(self, lastname):
        try:
            self.lastname.fill(lastname)
        except Exception as e:
            print(f" while entering the last name {e}")

    def set_email(self, email):
        try:
            self.email.fill(email)
        except Exception as e:
            print(f" while entering the email {e}")

    def set_telephone(self, telephone):
        try:
            self.telephone.fill(telephone)
        except Exception as e:
            print(f" while entering the telephone number {e}")

    def set_password(self, password):
        try:
            self.password.fill(password)
        except Exception as e:
            print(f" while entering the password {e}")

    def set_confirm_password(self, confirm_password):
        try:
            self.confirm_password.fill(confirm_password)
        except Exception as e:
            print(f" while entering the confirm_password {e}")

    def set_privacy_policy(self):
        try:
            self.privacy_policy.check()
        except Exception as e:
            print(f" while selecting the privacy_policy {e}")

    def set_continue_button(self):
        try:
            self.continue_button.click()
        except Exception as e:
            print(f" while clicking the continue_button {e}")

    def get_success_message(self):
        return self.success_message

    def get_newsletter(self):
        self.newsletter.check()



