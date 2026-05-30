from playwright.sync_api import Page, expect

def test_verify_title(page: Page):
    print("Start opne URL")
    page.goto("https://www.youtube.com/")
    expect(page).to_have_title("YouTube")
    print("Successful!")