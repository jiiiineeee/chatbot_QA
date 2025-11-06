import sys, os, time
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from src.utils.helpers import login
from src.pages.account_page import AccountPage

def test_account_management_002_info_display(driver):

    login(driver)
    time.sleep(1)
    account_page = AccountPage(driver)
    # account_page.go_to_account_page()
    account_page.load()

    name = account_page.get_name()
    email = account_page.get_email()
    phone = account_page.get_phone()

    print("\n=== 계정 정보 확인 ===")
    print(f"이름: {name}")
    print(f"이메일: {email}")
    print(f"휴대폰 번호: {phone}")
    print("=====================")

    # assert name == "금세연", f"❌ 이름 불일치: {name}"
    # assert email == "hs72jeong@naver.com", f"❌ 이메일 불일치: {email}"
    # assert "010-****-6153" in phone, f"❌ 휴대폰번호 불일치: {phone}"
    # print("✅ 모든 항목 일치!")
    try:
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.XPATH, "//h2[normalize-space(.)='기본 정보']")))
        time.sleep(0.5)
    except TimeoutException:
        driver.save_screenshot("debug_page.png")
        raise

    
    # TC_003: 계정관리 - 이름 변경 기능 검증
def test_account_management_003_edit_name(driver):
    
    login(driver)
    account_page = AccountPage(driver)
    account_page.go_to_account_page()

    # 변경 전 이름 확인
    before_name = account_page.get_name()

    # 새 이름 입력
    new_name = "금세연테스트"
    account_page.edit_name(new_name)

    # 변경 후 이름 확인
    after_name = account_page.get_current_name()

    assert after_name == new_name, f"❌ 이름 변경 실패: 기대={new_name}, 실제={after_name}"
    print(f"✅ 이름 변경 성공! '{before_name}' → '{after_name}'")

