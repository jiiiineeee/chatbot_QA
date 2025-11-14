import time
import pytest
from src.pages.account_page import AccountPage
from src.utils.helpers import login
from src.utils.helpers import format_error
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
    
# 계정관리 페이지 접근 함수
def go_to_account_page(driver):
    login(driver)
    page = AccountPage(driver)
    page.open_profile_menu()
    page.click_account()
    return page

#TC-ACCOUNT-016 계정보안기능(2단계인증)
@pytest.mark.order(1)
def test_account_016_security(driver):
    
    go_to_account_page(driver)
    
    # 2단계 인증설정 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//button[text()='2단계 인증 설정']"))
    ).click() #2단계 인증설정 버튼 클릭
    
    # QR코드창 생성확인
    QRcode = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//h2[@id=':r1:' and contains(@class,'MuiDialogTitle-root')]"))
    )
    assert QRcode.is_displayed(),format_error("TC-ACCOUNT-016","계정보안기능(2단계인증) 실패","QR 코드 창이 화면에 표시됨","QR 코드 창이 화면에 표시되지 않음")
    
#TC-ACCOUNT-017 본인확인정보(휴대폰인증)
@pytest.mark.order(2)
def test_account_017_phone(driver):
    
    go_to_account_page(driver)
    
    # 휴대폰인증 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//button[@id=':r3:' and text()='휴대폰 인증']"))
    ).click() #휴대폰인증 버튼 클릭


    try:
        iframe_locator = (By.CSS_SELECTOR, "iframe.imp-frame-danal-certification")
        WebDriverWait(driver, 15).until(
            EC.frame_to_be_available_and_switch_to_it(iframe_locator)
        )
                
        Cellphone = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.XPATH, "//button[@id='btnPass']"))
        )
        assert Cellphone.is_displayed(),format_error("TC-ACCOUNT-017","본인확인정보(휴대폰인증)실패","휴대폰 인증 페이지 표시됨","휴대폰 인증 페이지 표시되지 않음")
    except (TimeoutException, AssertionError):
        driver.save_screenshot("./screenshots/TC_ACCOUNT_17.png")
        raise
    finally:
        driver.switch_to.default_content()   
         
#TC-ACCOUNT-018 본인확인정보(공동인증서)
@pytest.mark.order(3)
def test_account_018_nice(driver):
    
    go_to_account_page(driver) 
    page = AccountPage(driver)
    # 공동인증서 인증 버튼 확인
    WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, "//button[@id=':r4:' and text()='공동인증서 인증']"))
    ).click() #공동인증서 버튼 클릭
    time.sleep(2)
    #공동인증서인증 창 확인
    page.new_page() 
    try:
        nice = WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((By.XPATH, "//img[@alt='NICE 아이디']"))
        )
        assert nice.is_displayed(),format_error("TC-ACCOUNT-018","본인확인정보(공동인증서)실패","NICE 페이지 표시됨","NICE 페이지 표시되지 않음")
    except (TimeoutException, AssertionError):
        driver.save_screenshot("./screenshots/TC_ACCOUNT_18.png")
        raise
    
#TC-ACCOUNT-019-1 (kakao)계정 연결하기
@pytest.mark.order(4)
def test_account_019_1_kakao(driver):
    go_to_account_page(driver)
    
    page = AccountPage(driver)   
    # (카카오)연결하기 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//p[text()='카카오']/ancestor::li//button[text()='연결하기']"))
    ).click() #(카카오)연결하기 버튼 클릭
    
    # (카카오)연결하기 창 생성확인
    page.new_page()

    kakao = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, "//article[@id='mainContent']//form"))
    )
    assert kakao.is_displayed(),format_error("TC-ACCOUNT-019-1","kakao 연결하기 검증실패","kakao 로그인 창이 생성됨","kakao 로그인 창이 생성되지 않음")
 
#TC-ACCOUNT-019-2 (naver)계정 연결하기
@pytest.mark.order(5)
def test_account_019_2_naver(driver):
    
    go_to_account_page(driver)
    page = AccountPage(driver)
    
    # (네이버)연결하기 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//p[text()='네이버']/ancestor::li//button[text()='연결하기']"))
    ).click() #(네이버)연결하기 버튼 클릭
    
    # (네이버)연결하기 창 생성
    page.new_page()

    naver = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, "//form[@id='frmNIDLogin']"))
    )
    assert naver.is_displayed(),format_error("TC-ACCOUNT-019-2","naver 연결하기 검증실패","naver 로그인 창이 생성됨","naver 로그인 창이 생성되지 않음")

#TC-ACCOUNT-019-3 (google)계정 연결하기
@pytest.mark.order(6)
def test_account_019_3_google(driver):
    go_to_account_page(driver)
    page = AccountPage(driver)
    
    # (구글)연결하기 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//p[text()='구글']/ancestor::li//button[text()='연결하기']"))
    ).click() #(구글)연결하기 버튼 클릭
    time.sleep(2)
    # (구글)연결하기 창 생성
    page.new_page()

    google = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, "//h1[@id='headingText']//span[text()='로그인']"))
    )
    assert google.is_displayed(),format_error("TC-ACCOUNT-019-3","google 연결하기 검증실패","google 로그인 창이 생성됨","google 로그인 창이 생성되지 않음")

#TC-ACCOUNT-019-4 (apple)계정 연결하기
@pytest.mark.order(7)
def test_account_019_4_apple(driver):
    go_to_account_page(driver)
    page = AccountPage(driver)

    # (애플)연결하기 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//p[text()='애플']/ancestor::li//button[text()='연결하기']"))
    ).click() #(애플)연결하기 버튼 클릭
    
    # (애플)연결하기 창 생성
    page.new_page()

    apple = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, "//input[@id='account_name_text_field']"))
    )
    assert apple.is_displayed(),format_error("TC-ACCOUNT-019-4","apple 연결하기 검증실패","apple 로그인 창이 생성됨","apple 로그인 창이 생성되지 않음")
#TC-ACCOUNT-019-5 (github)계정 연결하기
@pytest.mark.order(8)
def test_account_019_5_github(driver):
    go_to_account_page(driver)
    page = AccountPage(driver)

    # (깃허브)연결하기 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//p[text()='깃허브']/ancestor::li//button[text()='연결하기']"))
    ).click() #(깃허브)연결하기 버튼 클릭
    
    # (깃허브)연결하기 창 생성
    page.new_page()

    github = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, '//input[@type="submit" and @value="Sign in"]'))
    )
    assert github.is_displayed(),format_error("TC-ACCOUNT-019-5","github 연결하기 검증실패","github 로그인 창이 생성됨","github 로그인 창이 생성되지 않음")
#TC-ACCOUNT-019-6 (facebook)계정 연결하기
@pytest.mark.order(9)
def test_account_019_6_facebook(driver):
    go_to_account_page(driver)
    page = AccountPage(driver)

    # (페이스북)연결하기 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//p[text()='페이스북']/ancestor::li//button[text()='연결하기']"))
    ).click() #(페이스북)연결하기 버튼 클릭
    
    # (페이스북)연결하기 창 생성
    page.new_page()

    facebook = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, '//input[@type="submit" and @value="로그인"]'))
    )
    assert facebook.is_displayed(),format_error("TC-ACCOUNT-019-6","facebook 연결하기 검증실패","facebook 로그인 창이 생성됨","facebook 로그인 창이 생성되지 않음")
#TC-ACCOUNT-019-7 (whalespace)계정 연결하기
@pytest.mark.order(10)
def test_account_019_7_whalespace(driver):
    go_to_account_page(driver)
    page = AccountPage(driver)

    # (웨일스페이스)연결하기 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//p[text()='웨일스페이스']/ancestor::li//button[text()='연결하기']"))
    ).click() #(웨일스페이스)연결하기 버튼 클릭
    
    # (웨일스페이스)연결하기 창 생성
    page.new_page()

    whalespace = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, '//button[@id="loginStart" and text()="로그인"]'))
    )
    assert whalespace.is_displayed(),format_error("TC-ACCOUNT-019-7","whalespace 연결하기 검증살패","whalespace 로그인 창이 생성됨","whalespace 로그인 창이 생성되지 않음")
#TC-ACCOUNT-019-8 (microsoft)계정 연결하기
@pytest.mark.order(11)
def test_account_019_8_microsoft(driver):
    go_to_account_page(driver)
    page = AccountPage(driver)

    # (마이크로소프트)연결하기 버튼 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//p[text()='마이크로소프트']/ancestor::li//button[text()='연결하기']"))
    ).click() #(마이크로소프트)연결하기 버튼 클릭
    
    # (마이크로소프트)연결하기 창 생성
    page.new_page()

    microsoft = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, '//div[@role="heading" and text()="로그인"]'))
    )
    assert microsoft.is_displayed(),format_error("TC-ACCOUNT-019-8","microsoft 연결하기 검증실패","microsoft 로그인 창이 생성됨","microsoft 로그인 창이 생성되지 않음")
#TC-ACCOUNT-020 프로모션 알림기능 검증
@pytest.mark.order(12)
def test_account_020_promonoti(driver):
    go_to_account_page(driver)
    
    # 프로모션 알림기능 토글 확인
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, 'input[name="marketing"]'))
    ).click() #프로모션 알림기능 토글 클릭
    # 알림설정 성공 메세지가 나올때까지 대기
    message_element = WebDriverWait(driver, 5).until(
    EC.visibility_of_element_located((By.CSS_SELECTOR, "#notistack-snackbar"))
    )
    assert message_element.is_displayed(),format_error("TC-ACCOUNT-020","프로모션 알림기능 검증실패","프로모션 알림 토글 클릭 후 확인메세지 표시됨","프로모션 알림 토글 클릭 후 확인메세지 표시되지 않음") 
   
#TC-ACCOUNT-021 선호 언어 선택 기능 검증
@pytest.mark.order(13)
#@pytest.mark.flaky(reruns=1, reruns_delay=2) 
def test_account_021_preferlanguage(driver):
    go_to_account_page(driver)
    
    # 선호언어설정 드롭다운 확인
    language = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "div#mui-component-select-locale"))
    )
    language.click() #선호언어설정 드롭다운 클릭
    # 드롭다운 목록에서 입력값(=English) 클릭
    english_option = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "li[data-value='en-US']"))
    )
    english_option.click()
    # 선호언어변경 성공 메세지 나올때까지 대기
    message_element = WebDriverWait(driver, 5).until(
    EC.visibility_of_element_located((By.CSS_SELECTOR, "#notistack-snackbar"))
    )
    # # 언어설정 초기화(한국어)
    # language.click()
    # korean_option = WebDriverWait(driver, 10).until(
    # EC.element_to_be_clickable((By.CSS_SELECTOR, "li[data-value='ko-KR']"))
    # )
    # korean_option.click()
    assert message_element.is_displayed(),format_error("TC-ACCOINT-21","선호 언어 선택 기능 검증실패","선호언어변경 후 설정이 적용되었다는 메세지가 출력되어야 함","메세지가 출력되지 않음" )
    
#언어 초기화용 코드
@pytest.mark.order(14)    
def test_account_021_languagereset(driver):
    login(driver)
    """프로필 이미지를 클릭해 메뉴 열기"""
    WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "button.MuiAvatar-root.MuiAvatar-circular"))
    ).click()
    # 메뉴가 열릴 때까지 기다림
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "div[data-menu-id='locale_setting']"))
    ).click()                               
    language_button = WebDriverWait(driver, 15).until(
    EC.element_to_be_clickable((By.XPATH, "//p[text()='한국어(대한민국)']"))
    )
    language_button.click()
    