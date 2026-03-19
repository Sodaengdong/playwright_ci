# 구글 페이지 들어가서 제목이 Google인지 확인하는 자동화 테스트
from playwright.sync_api import Page, expect

def test_google(page: Page):
    page.goto("https://www.google.com")
    expect(page).to_have_title("Google")