from playwright.sync_api import Locator, Page, expect


class LoginPage:
    """Page Object for https://practicetestautomation.com/practice-test-login/"""

    URL = "https://practicetestautomation.com/practice-test-login/"

    def __init__(self, page: Page) -> None:
        self.page = page

        # Locators (role-based where the accessibility tree exposes them)
        self.heading: Locator = page.get_by_role("heading", name="Test login")
        self.username_input: Locator = page.get_by_role("textbox", name="Username")
        self.password_input: Locator = page.get_by_role("textbox", name="Password")
        self.submit_button: Locator = page.get_by_role("button", name="Submit")
        # The error message has no role/name in the a11y tree, so use its id.
        self.error_message: Locator = page.locator("#error")

    # Actions
    def open(self) -> None:
        self.page.goto(self.URL)

    def fill_username(self, username: str) -> None:
        self.username_input.fill(username)

    def fill_password(self, password: str) -> None:
        self.password_input.fill(password)

    def submit(self) -> None:
        self.submit_button.click()

    def login(self, username: str, password: str) -> None:
        self.fill_username(username)
        self.fill_password(password)
        self.submit()

    # Assertions
    def expect_loaded(self) -> None:
        expect(self.heading).to_be_visible()
        expect(self.username_input).to_be_visible()
        expect(self.password_input).to_be_visible()
        expect(self.submit_button).to_be_enabled()

    def expect_error(self, text: str) -> None:
        expect(self.error_message).to_be_visible()
        expect(self.error_message).to_have_text(text)
