import time
from selenium.webdriver.support.ui import WebDriverWait
from src.utils.helpers import login


def test_successful_login(driver):
    login(driver)
    try:
        WebDriverWait(driver, 10).until(
            lambda d: "login" not in d.current_url.lower()
        )
    except Exception:
        pass
    time.sleep(5)
    assert "login" not in driver.current_url.lower(), "로그인 후에도 URL에 \'login\'이 남아있습니다."

