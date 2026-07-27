from playwright.sync_api import sync_playwright


def open_page(url: str) -> None:
    """Otwiera wskazana strone w przegladarce sterowanej przez Playwright."""

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(url)
        page.wait_for_timeout(3000)
        browser.close()