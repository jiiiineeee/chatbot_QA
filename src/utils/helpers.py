import os
from dotenv import load_dotenv
from src.pages.login_page import LoginPage

def login(driver):
    load_dotenv()

    login_page = LoginPage(driver)
    login_page.load()

    username = os.getenv("QATRACK_USERNAME")
    password = os.getenv("QATRACK_PASSWORD")

    if not username or not password or username == "your_username":
        assert ".env 파일에 실제 QATRACK_USERNAME과 QATRACK_PASSWORD를 설정해야 합니다."
    login_page.login(username, password)
    
def format_error(tcid: str, message: str, expected, actual):
    return f"{tcid} | {message} | 예상: {expected}, 결과: {actual}"
