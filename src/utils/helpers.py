import os
import time

from dotenv import load_dotenv
from src.pages.login_page import LoginPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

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


class LanguageSwitcher:
    PROFILE_IMG = (By.CSS_SELECTOR, "button.MuiAvatar-root")
    LANGUAGE_MENU_ITEM = (By.CSS_SELECTOR, "div[data-menu-id='locale_setting']")

    LANG_OPTIONS = {
        "en": (By.XPATH, "//p[text()='American English']"),
        "ko": (By.XPATH, "//p[text()='한국어(대한민국)']"),
        "th": (By.XPATH, "//p[text()='ไทย (ไทย)']"),
        "ja": (By.XPATH, "//p[text()='日本語 (日本)']")
    }

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def change_language(self, lang_code):
        if lang_code not in self.LANG_OPTIONS:
            raise ValueError(f"'{lang_code}'는 지원되지 않는 언어 코드입니다. (en, ko, th, ja)")

        try:
            self.wait.until(EC.element_to_be_clickable(self.PROFILE_IMG)).click()
            time.sleep(0.1)
            self.wait.until(EC.element_to_be_clickable(self.LANGUAGE_MENU_ITEM)).click()
            time.sleep(0.1)
            lang_button_locator = self.LANG_OPTIONS[lang_code]
            self.wait.until(EC.element_to_be_clickable(lang_button_locator)).click()

            self.wait.until(EC.visibility_of_element_located(self.PROFILE_IMG))

        except TimeoutException:
            raise Exception(f"언어 변경({lang_code}) 중 프로필, 언어 설정, 또는 '{lang_code}' 버튼을 찾지 못했습니다.")