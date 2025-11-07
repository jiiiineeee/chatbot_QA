import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class AccountPage:
    URL = "https://qatrack.elice.io/"
    
    PROFILE_IMG = (By.XPATH, "//img[contains(@src, 'account_8848231_profile')]")
    ACCOUNT_BUTTON = (By.CSS_SELECTOR, 'a[href="https://accounts.elice.io"] span.MuiListItemText-primary')
    
    def __init__(self, driver):
        self.driver = driver
        
    def load(self):
        """헬피챗 페이지 열기"""
        self.driver.get(self.URL)
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.PROFILE_IMG)
        )
        
    def open_profile_menu(self):
        """프로필 이미지를 클릭해 메뉴 열기"""
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.PROFILE_IMG)
        ).click()
        # 메뉴가 열릴 때까지 기다림
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.ACCOUNT_BUTTON)
        )
        
    def click_account(self):
        """계정 관리 버튼 클릭 → 새 창으로 전환"""
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.ACCOUNT_BUTTON)
        ).click()
        # 새 창이 열릴 때까지 대기
        WebDriverWait(self.driver, 10).until(lambda d: len(d.window_handles) > 1)
        # 새 창으로 전환
        self.driver.switch_to.window(self.driver.window_handles[-1])
        
    def new_page(self):
        """새 창으로 전환"""
        # 새 창이 열릴 때까지 대기
        WebDriverWait(self.driver, 10).until(lambda d: len(d.window_handles) > 1)

        # 새 창으로 전환
        self.driver.switch_to.window(self.driver.window_handles[-1])
           
    # def click_2fa(self):
    #     #2단계 인증 설정 버튼 클릭 TC_ACCOUNT_016
    #     WebDriverWait(self.driver, 10).until(
    #         EC.element_to_be_clickable((By.XPATH, "//button[text()='2단계 인증 설정']"))
    #     ).click()