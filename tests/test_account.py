import pytest
from selenium import webdriver
from src.pages.account_page import AccountPage
from tests.test_login import login
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

def test_account_page(driver):
    login(driver)
    page = AccountPage(driver)

    # 2. 프로필 메뉴 열기
    page.open_profile_menu()
    time.sleep(3)

    # 3. 계정 관리 버튼 클릭 → 새 창으로 전환
    page.click_account()
    time.sleep(3)
    # 4. 새 창에서 요소 확인
    button_in_new_window = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//button[text()='2단계 인증 설정']"))
    ).click()
    time.sleep(5)
    assert button_in_new_window.is_displayed()
  
    #5. 2단계 인증 버튼 클릭
    page.click_2fa()    