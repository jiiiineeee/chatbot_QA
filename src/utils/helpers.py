import os

from src.pages.login_page import LoginPage

def login(driver):
    login_page = LoginPage(driver)
    login_page.load()

    username = os.getenv("QATRACK_USERNAME")
    password = os.getenv("QATRACK_PASSWORD")

    if not username or not password or username == "your_username":
        assert ".env 파일에 실제 QATRACK_USERNAME과 QATRACK_PASSWORD를 설정해야 합니다."
    login_page.login(username, password)

def format_error(tcid, error_msg, expected, actual):
    return f"\n\n[TC ID]: {tcid}\n[오류]: {error_msg}\n[예상]: {expected}\n[결과]: {actual}"