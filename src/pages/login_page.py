<<<<<<< HEAD
# src/pages/login_page.py
=======
>>>>>>> master
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
<<<<<<< HEAD
=======

>>>>>>> master

class LoginPage:
    URL = "https://accounts.elice.io/accounts/signin/me?continue_to=https%3A%2F%2Fqaproject.elice.io%2Fai-helpy-chat&lang=en-US&org=qaproject"

    USERNAME_INPUT = (By.NAME, 'loginId')
    PASSWORD_INPUT = (By.NAME, 'password')
    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Login']")
    HELPY_IMAGE = (By.XPATH, "//img[@alt='Helpy Pro Agent profile']")

    def __init__(self, driver):
        self.driver = driver

    def load(self):
        self.driver.get(self.URL)

    def enter_username(self, username):
        self.driver.find_element(*self.USERNAME_INPUT).send_keys(username)

    def enter_password(self, password):
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)

    def click_login_button(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()

    def wait_for_page_to_load(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.HELPY_IMAGE)
            )
            return self
        except TimeoutException:
            raise TimeoutException("로그인은 성공했으나, 메인 페이지 로딩에 실패했습니다 (이미지를 찾을 수 없음).")
