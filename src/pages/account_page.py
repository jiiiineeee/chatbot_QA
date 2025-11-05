import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

class AccountPage:
    URL = "https://qatrack.elice.io/ai-helpy-chat/agent"

    PROFILE_BTN = (By.CSS_SELECTOR,".img.MuiAvatar-img.css-1hy9t21")
    ACCOUNT_MANAGE_BTN = (By.CSS_SELECTOR,"MuiListItemText-root.css-1lsm35k")

def __init__(self, driver):
    self.driver = driver

def load(self):
    self.driver.get(self.URL)
    WebDriverWait(self.driver, 10).until(
        EC.presence_of_element_located(self.PROFILE_BTN)
    )
def open_profile_account(self):
        #프로필 버튼 클릭
        profile_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.PROFILE_BTN)
        )
        profile_btn.click()

        # 계정관리 클릭
        account_btn = WebDriverWait(self.driver, 5).until(
            EC.visibility_of_element_located(self.ACCOUNT_MANAGE_BTN)
        )
        account_btn.click()