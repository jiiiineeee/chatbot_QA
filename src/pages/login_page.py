import os
from dotenv import load_dotenv
from selenium.webdriver.common.by import By

from src.pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME_INPUT = (By.NAME, 'loginId')
    PASSWORD_INPUT = (By.NAME, 'password')
    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Login']")
    PROFILE_AVATAR_BUTTON = (By.CSS_SELECTOR, "button.MuiAvatar-root")

    def __init__(self, driver):
        super().__init__(driver)
        load_dotenv()
        self.url = os.getenv("LOGIN_URL")
        if not self.url:
            raise ValueError("LOGIN_URL이 .env 파일에 설정되지 않았습니다.")

    def load(self):
        self.load_url(self.url)

    def enter_username(self, username):
        self.send_keys(self.USERNAME_INPUT, username, "사용자 이름 입력")

    def enter_password(self, password):
        self.send_keys(self.PASSWORD_INPUT, password, "비밀번호 입력")

    def click_login_button(self):
        self.click(self.LOGIN_BUTTON, "로그인 버튼")

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()

    def wait_for_page_to_load(self):
        self.wait_visible(self.PROFILE_AVATAR_BUTTON, "프로필 아바타 버튼", 30)
        return self
