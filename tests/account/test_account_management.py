import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

from src.utils.helpers import login
from src.pages.account_page import AccountPage

def test_account_management_002_info_display(driver):

    login(driver)

    account_page = AccountPage(driver)
    account_page.go_to_account_page()

    name = account_page.get_name()
    email = account_page.get_email()
    phone = account_page.get_phone()

    print("\n=== 계정 정보 확인 ===")
    print(f"이름: {name}")
    print(f"이메일: {email}")
    print(f"휴대폰 번호: {phone}")
    print("=====================")

    assert name == "금세연", f"❌ 이름 불일치: {name}"
    assert email == "hs72jeong@naver.com", f"❌ 이메일 불일치: {email}"
    assert "010-****-6153" in phone, f"❌ 휴대폰번호 불일치: {phone}"
    print("✅ 모든 항목 일치!")
