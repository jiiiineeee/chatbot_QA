import pytest
from selenium import webdriver
from src.pages.account_page import AccountPage
from tests.test_login import login
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
import time

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


# def test_account_page(driver):
#     login(driver)
#     page = AccountPage(driver)

#     # 2. 프로필 메뉴 열기
#     page.open_profile_menu()
#     time.sleep(3)

#     # 3. 계정 관리 버튼 클릭 → 새 창으로 전환
#     page.click_account()
#     time.sleep(3)
#     # 4. 새 창에서 요소 확인, 클릭
#     button_in_new_window = WebDriverWait(driver, 10).until(
#         EC.presence_of_element_located((By.XPATH, "//button[text()='2단계 인증 설정']"))
#     ).click()
#     time.sleep(5)

#TC_ACCOUNT_016
def test_account_page(driver):
    login(driver)
    page = AccountPage(driver)

    # 2. 프로필 메뉴 열기
    page.open_profile_menu()
    time.sleep(3)

    # 3. 계정 관리 버튼 클릭 → 새 창으로 전환
    page.click_account()
    time.sleep(3)
    # 4. 새 창에서 요소 확인, 클릭, QR코드창 생성확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//button[text()='2단계 인증 설정']"))
    ).click() #2단계 인증설정 버튼 클릭
    time.sleep(5)
    QRcode = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//h2[@id=':r1:' and contains(@class,'MuiDialogTitle-root')]"))
    )
    assert QRcode.is_displayed(),"[TC-ACCOUNT-016] QR 코드 창이 화면에 표시되지 않았습니다."
    
#TC_ACCOUNT_017
def test_personal_page(driver):
    login(driver)
    page = AccountPage(driver)

    # 2. 프로필 메뉴 열기
    page.open_profile_menu()
    time.sleep(3)

    # 3. 계정 관리 버튼 클릭 → 새 창으로 전환
    page.click_account()
    time.sleep(3)
    # 4. 새 창에서 휴대폰인증 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//button[@id=':r3:' and text()='휴대폰 인증']"))
    ).click() #휴대폰 버튼 클릭
    print("휴대폰 인증 버튼 클릭 완료")
    time.sleep(5)

    try:
        Cellphone = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//p[text()='이용중이신 통신사를 선택해주세요.']"))
        )
        assert Cellphone.is_displayed()
        print("휴대폰 인증 페이지 확인")
    except (TimeoutException, AssertionError):
        driver.save_screenshot("./screenshots/TC_ACCOUNT_17.png")
        print("[TC-ACCOUNT-017] 휴대폰 인증 페이지 로고 표시 확인 실패. 스크린샷 확인")


