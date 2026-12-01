import pytest
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage

VALID_USERNAME = "student"
VALID_PASSWORD = "Password123"

SUCCESS_URL = "https://practicetestautomation.com/logged-in-successfully/"
USERNAME_ERROR = "Your username is invalid!"
PASSWORD_ERROR = "Your password is invalid!"


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    lp = LoginPage(page)
    lp.open()
    lp.expect_loaded()
    return lp


def test_valid_login(login_page: LoginPage, page: Page) -> None:
    login_page.login(VALID_USERNAME, VALID_PASSWORD)

    expect(page).to_have_url(SUCCESS_URL)
    expect(page.get_by_text("successfully logged in", exact=False)).to_be_visible()
    expect(page.get_by_role("link", name="Log out")).to_be_visible()


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("incorrectUser", VALID_PASSWORD, USERNAME_ERROR),
        (VALID_USERNAME, "incorrectPassword", PASSWORD_ERROR),
        ("incorrectUser", "incorrectPassword", USERNAME_ERROR),
    ],
    ids=["invalid-username", "invalid-password", "both-invalid"],
)
def test_invalid_login(
    login_page: LoginPage, page: Page, username: str, password: str, expected_error: str
) -> None:
    login_page.login(username, password)

    login_page.expect_error(expected_error)
    expect(page).to_have_url(LoginPage.URL)


@pytest.mark.parametrize(
    "username, password",
    [
        ("", ""),
        ("", VALID_PASSWORD),
        (VALID_USERNAME, ""),
    ],
    ids=["both-empty", "empty-username", "empty-password"],
)
def test_empty_fields(
    login_page: LoginPage, page: Page, username: str, password: str
) -> None:
    login_page.login(username, password)

    # The page has no HTML5 'required' validation; the server-side check shows an error
    # and the user stays on the login page.
    expect(login_page.error_message).to_be_visible()
    expect(page).to_have_url(LoginPage.URL)
