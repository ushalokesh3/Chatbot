from .base_page import BasePage


class LoginPage(BasePage):
    email_sel = 'input[type="email"]'
    password_sel = 'input[type="password"]'
    submit_sel = 'button[type="submit"]'

    def login(self, email: str, password: str):
        self.page.fill(self.email_sel, email)
        self.page.fill(self.password_sel, password)
        self.page.click(self.submit_sel)
