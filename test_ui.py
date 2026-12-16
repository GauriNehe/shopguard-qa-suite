import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope='module')
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        yield page
        browser.close()

def test_homepage_title(page):
    page.goto('https://automationexercise.com', wait_until='domcontentloaded')
    assert 'Automation Exercise' in page.title()

def test_invalid_login_error(page):
    page.goto('https://automationexercise.com/login', wait_until='domcontentloaded')
    page.locator("input[data-qa='login-email']").fill('fake_intern@qa.com')
    page.locator("input[data-qa='login-password']").fill('wrongpass123')
    page.locator("button[data-qa='login-button']").click()
    assert page.locator("p:has-text('Your email or password is incorrect!')").is_visible()

@pytest.mark.parametrize('keyword', ['Top', 'Jeans'])
def test_product_search(page, keyword):
    page.goto('https://automationexercise.com/products', wait_until='domcontentloaded')
    page.locator('#search_product').fill(keyword)
    page.locator('#submit_search').click()
    assert page.locator("h2.title:has-text('Searched Products')").is_visible()
    assert page.locator('.features_items .productinfo').count() > 0
