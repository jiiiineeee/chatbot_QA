import os
from dotenv import load_dotenv
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class LoginPage:
    USERNAME_INPUT = (By.NAME, 'loginId')
    PASSWORD_INPUT = (By.NAME, 'password')
    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Login']")
    HELPY_IMAGE = (By.XPATH, "//img[@alt='Helpy Pro Agent profile']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        load_dotenv()
        self.url = os.getenv("LOGIN_URL")
        if not self.url:
            raise ValueError("LOGIN_URL이 .env 파일에 설정되지 않았습니다.")

    def load(self):
        self.driver.get(self.url)

    def enter_username(self, username):
        self.wait.until(EC.visibility_of_element_located(self.USERNAME_INPUT)).send_keys(username)

    def enter_password(self, password):
        self.wait.until(EC.visibility_of_element_located(self.PASSWORD_INPUT)).send_keys(password)

    def click_login_button(self):
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()

    def wait_for_page_to_load(self):
        try:
            self.wait.until(
                EC.visibility_of_element_located(self.HELPY_IMAGE)
            )
            return self
        except TimeoutException:
            raise TimeoutException("로그인은 성공했으나, 메인 페이지 로딩에 실패했습니다 (이미지를 찾을 수 없음).")
