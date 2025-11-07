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
    
# 계정관리 페이지 접근 함수
def go_to_account_page(driver):
    login(driver)
    page = AccountPage(driver)
    page.open_profile_menu()
    time.sleep(3)
    page.click_account()
    time.sleep(3)
    return page

#TC_ACCOUNT_016 계정보안기능(2단계인증)
def test_account_016_security(driver):
    
    go_to_account_page(driver)
    
    # 4. 계정관리 창에서 요소 확인, 클릭
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//button[text()='2단계 인증 설정']"))
    ).click() #2단계 인증설정 버튼 클릭
    time.sleep(5)
    
    # 5. QR코드창 생성확인
    QRcode = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//h2[@id=':r1:' and contains(@class,'MuiDialogTitle-root')]"))
    )
    assert QRcode.is_displayed(),"[TC-ACCOUNT-016] QR 코드 창이 화면에 표시되지 않았습니다."
    
#TC_ACCOUNT_017 본인확인정보(휴대폰인증)
def test_account_017_phone(driver):
    
    go_to_account_page(driver)
    
    # 4. 새 창에서 휴대폰인증 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//button[@id=':r3:' and text()='휴대폰 인증']"))
    ).click() #휴대폰인증 버튼 클릭
    time.sleep(5)

    try:
        Cellphone = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//p[text()='이용중이신 통신사를 선택해주세요.']"))
        )
        assert Cellphone.is_displayed()
        print("휴대폰 인증 페이지 확인")
    except (TimeoutException, AssertionError):
        driver.save_screenshot("./screenshots/TC_ACCOUNT_17.png")
        print("[TC-ACCOUNT-017] 휴대폰 인증 페이지 표시 확인 실패. 스크린샷 확인")
        raise
    
#TC_ACCOUNT_018 본인확인정보(공동인증서)
def test_account_018_nice(driver):
    
    go_to_account_page(driver) #로그인->계정관리창 진입함수
    page = AccountPage(driver)
    # 4. 계정관리 창에서 공동인증서 인증 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//button[@id=':r4:' and text()='공동인증서 인증']"))
    ).click() #공동인증서 버튼 클릭
    print("공동인증서 인증 버튼 클릭 완료")
    time.sleep(5)
    #5. 공동인증서인증 창에서 요소찾기
    page.new_page() 
    try:
        nice = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//img[@alt='NICE 아이디']"))
        )
        assert nice.is_displayed()
        print("공동인증서 인증 페이지 확인")
    except (TimeoutException, AssertionError):
        driver.save_screenshot("./screenshots/TC_ACCOUNT_18.png")
        print("[TC-ACCOUNT-018] 공동인증서 인증 페이지 표시 확인 실패. 스크린샷 확인")
        raise
    
#TC_ACCOUNT_019 (kakao)계정 연결하기
def test_account_019_kakao(driver):
    go_to_account_page(driver)
    
    page = AccountPage(driver)   
    # 4. 계정관리 창에서 (카카오)연결하기 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//p[text()='카카오']/ancestor::li//button[text()='연결하기']"))
    ).click() #(카카오)연결하기 버튼 클릭
    time.sleep(5)
    
    # 5. (카카오)연결하기 창 생성
    page.new_page()

    kakao = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, "//article[@id='mainContent']//form"))
    )
    assert kakao.is_displayed(),"[TC-ACCOUNT-019] kakao 연결하기 검증실패, 버튼을 클릭하였으나 새로운 창이 생성되지 않음"
 
#TC_ACCOUNT_019 (naver)계정 연결하기
def test_account_019_naver(driver):
    
    go_to_account_page(driver)
    page = AccountPage(driver)
    
    # 4. 계정관리 창에서 (네이버)연결하기 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//p[text()='네이버']/ancestor::li//button[text()='연결하기']"))
    ).click() #(네이버)연결하기 버튼 클릭
    time.sleep(5)
    
    # 5. (네이버)연결하기 창 생성
    page.new_page()

    naver = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, "//form[@id='frmNIDLogin']"))
    )
    assert naver.is_displayed(),"[TC-ACCOUNT-019] naver 연결하기 검증실패, 버튼을 클릭하였으나 새로운 창이 생성되지 않음"

#TC_ACCOUNT_019 (google)계정 연결하기
def test_account_019_google(driver):
    go_to_account_page(driver)
    page = AccountPage(driver)
    
    # 4. 계정관리 창에서 (구글)연결하기 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//p[text()='구글']/ancestor::li//button[text()='연결하기']"))
    ).click() #(구글)연결하기 버튼 클릭
    time.sleep(5)
    
    # 5. (구글)연결하기 창 생성
    page.new_page()

    google = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, "//h1[@id='headingText']//span[text()='로그인']"))
    )
    assert google.is_displayed(),"[TC-ACCOUNT-019] google 연결하기 검증실패, 버튼을 클릭하였으나 새로운 창이 생성되지 않음"

#TC_ACCOUNT_019 (apple)계정 연결하기
def test_account_019_apple(driver):
    go_to_account_page(driver)
    page = AccountPage(driver)

    # 4. 계정관리 창에서 (애플)연결하기 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//p[text()='애플']/ancestor::li//button[text()='연결하기']"))
    ).click() #(애플)연결하기 버튼 클릭
    time.sleep(5)
    
    # 5. (애플)연결하기 창 생성
    page.new_page()

    apple = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, "//input[@id='account_name_text_field']"))
    )
    assert apple.is_displayed(),"[TC-ACCOUNT-019] apple 연결하기 검증실패, 버튼을 클릭하였으나 새로운 창이 생성되지 않음"

#TC_ACCOUNT_019 (github)계정 연결하기
def test_account_019_github(driver):
    go_to_account_page(driver)
    page = AccountPage(driver)

    # 4. 계정관리 창에서 (깃허브)연결하기 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//p[text()='깃허브']/ancestor::li//button[text()='연결하기']"))
    ).click() #(깃허브)연결하기 버튼 클릭
    time.sleep(5)
    
    # 5. (깃허브)연결하기 창 생성
    page.new_page()

    github = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, '//input[@type="submit" and @value="Sign in"]'))
    )
    assert github.is_displayed(),"[TC-ACCOUNT-019] github 연결하기 검증실패, 버튼을 클릭하였으나 새로운 창이 생성되지 않음"

#TC_ACCOUNT_019 (facebook)계정 연결하기
def test_account_019_facebook(driver):
    go_to_account_page(driver)
    page = AccountPage(driver)

    # 4. 계정관리 창에서 (페이스북)연결하기 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//p[text()='페이스북']/ancestor::li//button[text()='연결하기']"))
    ).click() #(페이스북)연결하기 버튼 클릭
    time.sleep(5)
    
    # 5. (페이스북)연결하기 창 생성
    page.new_page()

    facebook = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, '//input[@type="submit" and @value="로그인"]'))
    )
    assert facebook.is_displayed(),"[TC-ACCOUNT-019] facebook 연결하기 검증실패, 버튼을 클릭하였으나 새로운 창이 생성되지 않음"

#TC_ACCOUNT_019 (whalespace)계정 연결하기
def test_account_019_whalespace(driver):
    go_to_account_page(driver)
    page = AccountPage(driver)

    # 4. 계정관리 창에서 (웨일스페이스)연결하기 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//p[text()='웨일스페이스']/ancestor::li//button[text()='연결하기']"))
    ).click() #(웨일스페이스)연결하기 버튼 클릭
    time.sleep(5)
    
    # 5. (웨일스페이스)연결하기 창 생성
    page.new_page()

    whalespace = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, '//button[@id="loginStart" and text()="로그인"]'))
    )
    assert whalespace.is_displayed(),"[TC-ACCOUNT-019] whalespace 연결하기 검증실패, 버튼을 클릭하였으나 새로운 창이 생성되지 않음"

#TC_ACCOUNT_019 (microsoft)계정 연결하기
def test_account_019_microsoft(driver):
    go_to_account_page(driver)
    page = AccountPage(driver)

    # 4. 계정관리 창에서 (웨일스페이스)연결하기 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//p[text()='마이크로소프트']/ancestor::li//button[text()='연결하기']"))
    ).click() #(웨일스페이스)연결하기 버튼 클릭
    time.sleep(5)
    
    # 5. (웨일스페이스)연결하기 창 생성
    page.new_page()

    microsoft = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, '//div[@role="heading" and text()="로그인"]'))
    )
    assert microsoft.is_displayed(),"[TC-ACCOUNT-019] microsoft 연결하기 검증실패, 버튼을 클릭하였으나 새로운 창이 생성되지 않음"
                                                                                                                       