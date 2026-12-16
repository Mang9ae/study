import pytest
from playwright.sync_api import expect


def test_login_success(page, login_page):
    login_page.login("standard_user", "secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("locked_out_user", "secret_sauce", "locked out"),
        ("standard_user", "wrong_pw", "do not match"),
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
    ],
)
def test_login_failure(login_page, username, password, expected_error):
    login_page.login(username, password)
    expect(login_page.error).to_contain_text(expected_error)