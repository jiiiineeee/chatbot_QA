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
    login_page.wait_for_page_to_load()
    
def format_error(tcid: str, message: str, expected, actual):
    return f"{tcid} | {message} | 예상: {expected}, 결과: {actual}"

# Selenium의 기본 click이 막힐 때를 대비해 JS로 강제 클릭
def scroll_and_js_click(driver, element):
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    driver.execute_script("arguments[0].click();", element)
    
class LanguageSwitcher:
    PROFILE_IMG = (By.CSS_SELECTOR, "button.MuiAvatar-root")

    LANGUAGE_MENU_ITEM = (By.CSS_SELECTOR, "div[data-menu-id='locale_setting']")

    ACCOUNT_MANAGEMENT = (By.XPATH, "//div[@data-elice-user-profile-content='true']//a[1]")
    PAYMENT_HISTORY = (By.XPATH, "//div[@data-elice-user-profile-content='true']//a[2]")
    EXTRA_TEXT = (By.XPATH, "//p[text()='Extra' or text()='기타' or text()='その他' or text()='เพิ่มเติม']")
    CUSTOMER_CENTER = (By.XPATH,
                       "//p[text()='Customer Center' or text()='고객센터' or text()='カスタマーセンター' or text()='ศูนย์บริการลูกค้า']")
    LOGOUT_BUTTON = (By.XPATH, "//p[text()='Logout' or text()='로그아웃' or text()='ログアウト' or text()='ออกจากระบบ']")

    LANG_OPTIONS = {
        "en": (By.XPATH, "//p[text()='American English']"),
        "ko": (By.XPATH, "//p[text()='한국어(대한민국)']"),
        "th": (By.XPATH, "//p[text()='ไทย (ไทย)']"),
        "ja": (By.XPATH, "//p[text()='日本語 (日本)']")
    }

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def open_profile_modal(self):
        try:
            self.wait.until(EC.element_to_be_clickable(self.PROFILE_IMG)).click()
            self.wait.until(EC.visibility_of_element_located(self.ACCOUNT_MANAGEMENT))
        except TimeoutException:
            raise Exception("프로필 모달을 열 수 없습니다.")

    def change_language(self, lang_code):
        if lang_code not in self.LANG_OPTIONS:
            raise ValueError(f"'{lang_code}'는 지원되지 않는 언어 코드입니다. (en, ko, th, ja)")

        try:
            self.open_profile_modal()
            self.wait.until(EC.element_to_be_clickable(self.LANGUAGE_MENU_ITEM)).click()

            lang_button_locator = self.LANG_OPTIONS[lang_code]
            self.wait.until(EC.element_to_be_clickable(lang_button_locator)).click()

            self.wait.until(EC.visibility_of_element_located(self.PROFILE_IMG))

        except TimeoutException:
            raise Exception(f"언어 변경({lang_code}) 중 프로필, 언어 설정, 또는 '{lang_code}' 버튼을 찾지 못했습니다.")

    # ⭐️ (신규) 텍스트 getter 메서드들
    def get_account_management_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.ACCOUNT_MANAGEMENT)).text
        except TimeoutException:
            return None

    def get_payment_history_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.PAYMENT_HISTORY)).text
        except TimeoutException:
            return None

    def get_language_settings_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.LANGUAGE_MENU_ITEM)).text
        except TimeoutException:
            return None

    def get_extra_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.EXTRA_TEXT)).text
        except TimeoutException:
            return None

    def get_customer_center_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.CUSTOMER_CENTER)).text
        except TimeoutException:
            return None

    def get_logout_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.LOGOUT_BUTTON)).text
        except TimeoutException:
            return None
