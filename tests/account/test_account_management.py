import sys, os, time, pytest
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from src.pages.account_page import AccountPage
from src.utils.helpers import login, format_error


# TC-ACCOUNT-002
def test_account_002_info_display(driver):
    login(driver)
    time.sleep(1)
    account_page = AccountPage(driver)
    account_page.load()

    name = account_page.get_name()
    email = account_page.get_email()
    phone = account_page.get_phone()

    print("\n=== 계정 정보 확인 ===")
    print(f"이름: {name}")
    print(f"이메일: {email}")
    print(f"휴대폰 번호: {phone}")
    print("=====================")

    try:
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located(
            (By.XPATH, "//h2[normalize-space(.)='기본 정보']")))
        time.sleep(0.5)
    except TimeoutException:
        driver.save_screenshot("debug_page.png")
        raise


#TC-ACCOUNT-003~007
@pytest.mark.parametrize("case_name, new_name", [
    ("TC-ACCOUNT-003", "엘리스"),                
    ("TC-ACCOUNT-004", "⭐️⭐️⭐️"),                
    ("TC-ACCOUNT-005", "!!!!!"),                
    ("TC-ACCOUNT-006", "나의이름은테스터입니다"),  
    ("TC-ACCOUNT-007", " "),                    
])
def test_account_003_to_007_edit_name(driver, case_name, new_name):
    login(driver)
    time.sleep(1)
    account_page = AccountPage(driver)
    account_page.load()

    before_name = account_page.get_name()
    print(f"기존 이름: {before_name}")

    # 공백 입력 시 저장 버튼 비활성화만 확인 후 종료 (PASS 처리)
    if new_name.strip() == "":
        print("공백 입력 테스트 시작 (버튼 비활성화 확인)")
        edit_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH,
            "//tr[td[normalize-space()='이름']]//button[@type='button']"))
        )
        edit_button.click()

        name_input = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, "//input[@name='fullname']"))
        )
        name_input.send_keys(Keys.CONTROL, "a")
        name_input.send_keys(Keys.DELETE)
        name_input.send_keys(" ")

        save_button = driver.find_element(By.XPATH, "//button[normalize-space()='완료']")
        disabled = save_button.get_attribute("disabled")
        assert disabled is not None, \
            format_error("TC-ACCOUNT-003", "공백 입력 시 버튼 활성화 오류", "비활성화", "활성화")
        print("공백 입력 시 버튼 비활성화 정상 동작")
        return  # 공백 케이스 PASS 후 종료

    # 공백이 아닌 경우: 이름 변경 수행
    account_page.edit_name(new_name)
    after_name = account_page.get_current_name()

    assert after_name == new_name, \
        format_error("TC-ACCOUNT-003", "이름 변경 실패", new_name, after_name)
    print(f"이름 변경 성공: '{before_name}' → '{after_name}'")

    #rollback (원래 이름 복구)
    if after_name != before_name:
        try:
            print("테스트 종료 후 이름 복구 중...")

            try:
                WebDriverWait(driver, 10).until_not(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='alert']"))
                )
                print("성공 알림 사라짐, 복구 진행")
            except TimeoutException:
                print("알림이 사라지지 않았지만 계속 진행함")

            account_page.edit_name(before_name)
            rollback_name = account_page.get_current_name()

            assert rollback_name == before_name, \
                format_error("TC-ACCOUNT-003", "복구 실패", before_name, rollback_name)
            print(f"이름 복구 완료: '{rollback_name}' 로 되돌림")

        except Exception as e:
            print(f"복구 중 오류 발생: {e}")
    else:
        print("이름이 변경되지 않아 복구 불필요.")
        

##TC-ACCOUNT-008
@pytest.mark.parametrize("invalid_email", [
    "invalidEmail.com",  
    "abc@",              
    "@gmail.com",        
    "테스트이메일",        
    "email@@test.com"    
])
def test_account_008_invalid_email(driver, invalid_email):
    #TC-ACCOUNT-008: 잘못된 이메일 형식 시 인증메일 발송 버튼 비활성화 확인
    login(driver)
    time.sleep(1)
    account_page = AccountPage(driver)
    account_page.load()

    print(f"\n=== 이메일 유효성 검증 테스트 시작: 입력값 = '{invalid_email}' ===")
    is_disabled = account_page.edit_email(invalid_email)

    assert is_disabled, format_error(
        "TC-ACCOUNT-008",
        "잘못된 이메일 입력 시 버튼이 비활성화되지 않음",
        "비활성화",
        "활성화됨"
    )
    print("이메일 형식 검증 테스트 통과")


# TC-ACCOUNT-009
def test_account_009_valid_phone(driver):
    login(driver)
    time.sleep(3)
    page = AccountPage(driver)
    page.load()

    page.set_phone_input("01012345678")

    assert page.is_request_btn_enabled(), format_error(
        "TC-ACCOUNT-009",
        "유효한 번호 입력 시 인증 요청 버튼이 비활성화됨",
        "활성화",
        "비활성화"
    )


# TC-ACCOUNT-010
def test_account_010_duplicate_phone(driver):
    login(driver)
    time.sleep(3)
    page = AccountPage(driver)
    page.load()

    page.set_phone_input("01052896153")

    WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'인증 요청')]"))
    ).click()

    # 오류 메시지 검증
    #예상 문구 : "이미 사용중인 핸드폰 번호 입니다." , 오류 메시지 부분일치 검사 
    error_text = page.get_duplicate_error_text()
    assert error_text and "이미 사용중인" in error_text, format_error(
        "TC-ACCOUNT-010",
        "중복 번호 입력 시 오류 문구가 표시되지 않음",
        "오류 문구 표시",
        f"표시 안됨 (결과: {error_text})"
    )

# TC-ACCOUNT-011
def test_account_011_invalid_input_phone(driver):
    login(driver)
    time.sleep(3)
    page = AccountPage(driver)
    page.load()

    page.set_phone_input("테스트!@#")

    # 숫자 이외 입력 시 입력 차단됨.
    current_val = page.get_phone_value()
    assert current_val == "", format_error(
        "TC-ACCOUNT-011",
        "문자/특수문자 입력이 차단되지 않음",
        "입력 차단",
        f"입력됨({current_val})"
    )

# TC-ACCOUNT-012(자동 하이픈 변환 검증)
def test_account_012_auto_hyphen_phone(driver):
    login(driver)
    time.sleep(3)
    page = AccountPage(driver)
    page.load()
    
    page.set_phone_input("01055555555")

    displayed = page.get_phone_value()
    assert displayed == "010-5555-5555", format_error(
        "TC-ACCOUNT-012",
        "자동 하이픈 변환 실패",
        "010-5555-5555",
        displayed
    )

# TC-ACCOUNT-013-1
def test_account_management_013_1_valid_password(driver):
    from src.utils.helpers import login
    login(driver)
    time.sleep(2)

    page = AccountPage(driver)
    page.load()

    is_enabled = page.edit_password_fields("dkssud1234!!", "dkssud1234!!")
    assert is_enabled, format_error(
        "TC-ACCOUNT-013_1",
        "유효한 비밀번호 입력 후 완료 버튼이 활성화되지 않음",
        "완료 버튼 활성화됨(True)",
        "비활성화 상태(False)"
    )
    
# TC-ACCOUNT-013-2
def test_account_management_013_2_invalid_password_format(driver):
    from src.utils.helpers import login
    login(driver)
    time.sleep(2)

    page = AccountPage(driver)
    page.load()

    page.edit_password_fields("1212121212", "1212121212")

    error_text = page.get_password_error_text()

    assert error_text == "비밀번호를 더 강력하게 만들어주세요! 영문, 숫자, 특수문자를 포함해 8자 이상으로 조합해보세요.", format_error(
        "TC-ACCOUNT-013-2",
        "비밀번호 형식 오류 문구 불일치",
        "비밀번호를 더 강력하게 만들어주세요! 영문, 숫자, 특수문자를 포함해 8자 이상으로 조합해보세요.",
        error_text or "표시되지 않음"
    )
