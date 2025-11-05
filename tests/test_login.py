import pytest
import os
import time
from src.pages.login_page import LoginPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_successful_login(driver):
    login_page = LoginPage(driver)
    login_page.load()

    username = os.getenv("QATRACK_USERNAME")
    password = os.getenv("QATRACK_PASSWORD")

    if not username or not password or username == "your_username":
        pytest.skip(".env 파일에 실제 QATRACK_USERNAME과 QATRACK_PASSWORD를 설정해야 합니다.")

    login_page.login(username, password)

    try:
        WebDriverWait(driver, 10).until(
            lambda d: "login" not in d.current_url.lower()
        )
    except Exception:
        pass
    time.sleep(5)
    assert "login" not in driver.current_url.lower(), "로그인 후에도 URL에 \'login\'이 남아있습니다."
