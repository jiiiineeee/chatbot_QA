import os
import json
import time
import pytest
from dotenv import load_dotenv
from src.pages.login_page import LoginPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException, \
    StaleElementReferenceException


def login(driver):
    load_dotenv()

    login_page = LoginPage(driver)
    login_page.load()

    username = os.getenv("QATRACK_USERNAME")
    password = os.getenv("QATRACK_PASSWORD")

    if not username or not password or username == "your_username":
        pytest.fail(".env 파일에 실제 QATRACK_USERNAME과 QATRACK_PASSWORD를 설정해야 합니다.")
    login_page.login(username, password)
    time.sleep(3)
    login_page.wait_for_page_to_load()

    # 언어를 한국어로 초기화
    switcher = LanguageSwitcher(driver)
    switcher.change_language("ko")
    login_page.wait_for_page_to_load()
    time.sleep(1)
    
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

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10, ignored_exceptions=[StaleElementReferenceException])
        self._load_languages()

    def _safe_click(self, locator: tuple):
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
        except ElementClickInterceptedException:
            element = self.wait.until(EC.presence_of_element_located(locator))
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});", element)
            self.driver.execute_script("arguments[0].click();", element)
        except TimeoutException:
            raise TimeoutException(f"요소를 클릭하는 데 실패했습니다 (Timeout): {locator}")

    def _load_languages(self):
        base_dir = os.path.dirname(os.path.dirname(__file__))
        file_path = os.path.join(base_dir, "resources", "languages.json")
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                self.languages = json.load(f)
        except FileNotFoundError:
            raise RuntimeError(f"Language configuration file not found at {file_path}")

        self.LANG_OPTIONS = {
            lang: (By.XPATH, data["xpath"]) for lang, data in self.languages.items()
        }

    def open_profile_modal(self):
        try:
            self.wait.until(EC.element_to_be_clickable(self.PROFILE_IMG)).click()
            self.wait.until(EC.visibility_of_element_located(self.ACCOUNT_MANAGEMENT))
        except TimeoutException:
            raise TimeoutException("프로필 모달을 열 수 없습니다.")

    def change_language(self, lang_code, sleep=1):
        if lang_code not in self.LANG_OPTIONS:
            supported_langs = ", ".join(self.LANG_OPTIONS.keys())
            raise ValueError(f"'{lang_code}'는 지원되지 않는 언어 코드입니다. ({supported_langs})")

        try:
            self.open_profile_modal()

            self._safe_click(self.LANGUAGE_MENU_ITEM)

            lang_button_locator = self.LANG_OPTIONS[lang_code]
            self._safe_click(lang_button_locator)

            self.wait.until(EC.invisibility_of_element_located(self.ACCOUNT_MANAGEMENT))

        except TimeoutException as e:
            raise TimeoutException(f"언어 변경({lang_code}) 중 타임아웃 발생: {e}")

    def get_account_management_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.ACCOUNT_MANAGEMENT)).text
        except TimeoutException:
            raise TimeoutException("계정 관리 메뉴를 찾을 수 없습니다.")

    def get_payment_history_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.PAYMENT_HISTORY)).text
        except TimeoutException:
            raise TimeoutException("결제 내역 메뉴를 찾을 수 없습니다.")

    def get_language_settings_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.LANGUAGE_MENU_ITEM)).text
        except TimeoutException:
            raise TimeoutException("언어 설정 메뉴를 찾을 수 없습니다.")

    def get_extra_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.EXTRA_TEXT)).text
        except TimeoutException:
            raise TimeoutException("기타 메뉴를 찾을 수 없습니다.")

    def get_customer_center_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.CUSTOMER_CENTER)).text
        except TimeoutException:
            raise TimeoutException("고객센터 메뉴를 찾을 수 없습니다.")

    def get_logout_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.LOGOUT_BUTTON)).text
        except TimeoutException:
            raise TimeoutException("로그아웃 버튼을 찾을 수 없습니다.")
