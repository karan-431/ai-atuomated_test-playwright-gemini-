import os
from playwright.sync_api import Page, expect


def test_demoblaze_e2e(page: Page):

    os.makedirs("reports", exist_ok=True)

    page.goto("https://demoblaze.com")

    expect(page.locator("#nava")).to_have_text("PRODUCT STORE")

    page.click("text=Phones")
    page.click("text=Samsung galaxy s6")

    page.on("dialog", lambda d: d.accept())
    page.click("text=Add to cart")

    page.wait_for_timeout(3000)

    page.screenshot(path="reports/product.png", full_page=True)
