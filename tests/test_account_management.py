from datetime import datetime
import pytest
import platform

from selenium.webdriver.common.keys import Keys 
from src.pages.account_page import AccountPage
from src.pages.login_page import LoginPage
from src.utils.helpers import login, format_error



def go_to_account_page(driver):
    login(driver)
    LoginPage(driver).wait_for_page_to_load()
    page = AccountPage(driver)
    page.load()
    return page


# TC-ACCOUNT-002 기본 정보 표시
def test_account_002_info_display(driver):
    page = go_to_account_page(driver)

    assert page.get_name() != ""
    assert page.get_email() != ""
    assert page.get_phone() != ""


# TC-ACCOUNT-003~006 이름 변경
@pytest.mark.parametrize("tc_id, new_name", [
    ("TC-ACCOUNT-003", "엘리스"),
    ("TC-ACCOUNT-004", "⭐️⭐️⭐️"),
    ("TC-ACCOUNT-005", "!!!!!"),
    ("TC-ACCOUNT-006", "나의이름은테스터입니다"),
])
def test_account_003_to_006_edit_name(driver, tc_id, new_name):
    page = go_to_account_page(driver)

    before = page.get_name()
    page.edit_name(new_name)
    after = page.get_current_name()

    assert after == new_name, format_error(tc_id, "이름 변경 실패", new_name, after)

    page.edit_name(before)
    rollback = page.get_current_name()
    assert rollback == before, format_error(tc_id, "이름 롤백 실패", before, rollback)


# TC-ACCOUNT-007 공백 불가
def test_account_007_edit_name_blank(driver):
    page = go_to_account_page(driver)

    page.click(page.NAME_EDIT_BTN, "이름 수정 버튼")

    name_input = page.wait_visible(page.NAME_INPUT, "이름 입력창")

    if platform.system() == "Darwin":
        name_input.send_keys(Keys.COMMAND, "a")
    else:
        name_input.send_keys(Keys.CONTROL, "a")
    name_input.send_keys(Keys.DELETE)

    save_btn = page.find(page.PW_COMPLETE_BTN, "완료 버튼")

    assert not save_btn.is_enabled(), format_error(
        "TC-ACCOUNT-007", "공백 입력 시 저장버튼 활성화됨", "비활성", "활성"
    )


# TC-ACCOUNT-008 이메일 형식 검증
@pytest.mark.parametrize("invalid_email", [
    "invalidEmail.com",
    "abc@",
    "@gmail.com",
    "테스트이메일",
    "email@@test.com"
])
def test_account_008_invalid_email(driver, invalid_email):
    page = go_to_account_page(driver)

    is_disabled = page.edit_email(invalid_email)

    assert is_disabled, format_error(
        "TC-ACCOUNT-008",
        "잘못된 이메일 입력 시 인증메일 발송 버튼 활성화됨",
        "비활성화",
        "활성화됨"
    )


# TC-ACCOUNT-009 정상 전화번호
def test_account_009_valid_phone(driver):
    page = go_to_account_page(driver)

    page.set_phone_input("01012345678")

    assert page.is_request_btn_enabled(), format_error(
        "TC-ACCOUNT-009", "유효한 번호인데 비활성화됨", "활성", "비활성"
    )


# TC-ACCOUNT-011 문자/특수문자 차단
def test_account_011_invalid_input_phone(driver):
    page = go_to_account_page(driver)

    page.set_phone_input("테스트!@#")

    val = page.get_phone_value()

    assert val == "", format_error(
        "TC-ACCOUNT-011", "문자/특수문자 입력 차단 실패", "차단", f"입력됨({val})"
    )


# TC-ACCOUNT-012 자동 하이픈 변환
def test_account_012_auto_hyphen_phone(driver):
    page = go_to_account_page(driver)

    page.set_phone_input("01055555555")

    displayed = page.get_phone_value()
    assert displayed == "010-5555-5555", format_error(
        "TC-ACCOUNT-012",
        "자동 하이픈 변환 실패",
        "010-5555-5555",
        displayed
    )


# TC-ACCOUNT-013-1 정상 비밀번호
def test_account_013_1_valid_password(driver):
    page = go_to_account_page(driver)

    enabled = page.edit_password_fields("xptmxm1234!!", "xptmxm1234!!")

    assert enabled, format_error(
        "TC-ACCOUNT-013_1",
        "유효한 비밀번호인데 완료버튼 비활성",
        "활성",
        "비활성"
    )


# TC-ACCOUNT-013-2 비밀번호 형식 오류
def test_account_013_2_invalid_password_format(driver):
    page = go_to_account_page(driver)

    page.edit_password_fields("1212121212", "1212121212")

    error = page.get_password_error_text()
    expected = (
        "비밀번호를 더 강력하게 만들어주세요! 영문, 숫자, 특수문자를 포함해 "
        "8자 이상으로 조합해보세요."
    )

    assert error == expected, format_error(
        "TC-ACCOUNT-013-2",
        "비밀번호 오류 문구 다름",
        expected,
        error or "표시 안됨"
    )
