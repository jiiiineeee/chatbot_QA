from datetime import datetime
import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait

from src.pages.history_page import ChatHistoryPage
from src.utils.helpers import format_error


@pytest.fixture(scope="function")
def created_history(driver):
    page = ChatHistoryPage(driver)
    page.load()
    unique_message = f"TEST_{datetime.now().strftime('%m%d_%H%M')}"
    page.send_message(unique_message)

    time.sleep(1)
    return unique_message


# TC-HISTORY-001
def test_history_001_create_new_chat(driver):
    tc_id = "TC-HISTORY-001"
    page = ChatHistoryPage(driver)
    page.load()

    unique_text = f"TEST_{datetime.now().strftime('%m%d_%H%M')}"
    page.send_message(unique_text)

    page.wait.until(EC.presence_of_element_located(
        (By.XPATH, f"//*[contains(text(), '{unique_text}')]")
    ))

    time.sleep(1)

    top_text = page.get_all_histories()[0].text.strip()
    assert unique_text in top_text, format_error(
        tc_id,
        "신규 히스토리가 목록 상단에 없음",
        f"'{unique_text}'",
        f"'{top_text}'"
    )


# TC-HISTORY-002
def test_history_002_open_existing_chat(driver):
    tc_id = "TC-HISTORY-002"
    page = ChatHistoryPage(driver)
    page.load()

    histories = page.get_all_histories()
    count = len(histories)
    assert count > 0, format_error(tc_id, "히스토리 존재", ">0", count)

    target = histories[0]
    target.click()

    try:
        page.wait.until(EC.visibility_of_element_located(page.CHAT_INPUT))
    except TimeoutException:
        raise AssertionError(format_error(tc_id, "대화창 미표시", "표시됨", "표시 안됨"))


# TC-HISTORY-003
def test_history_003_display_existing_histories(driver):
    tc_id = "TC-HISTORY-003"
    page = ChatHistoryPage(driver)
    page.load()

    histories = page.get_all_histories()
    count = len(histories)
    assert count > 0, format_error(tc_id, "히스토리 존재 여부", ">0", count)

    empty_names = [h for h in histories if not h.text.strip()]
    assert not empty_names, format_error(tc_id, "히스토리 이름 표시", "모두 있음", f"{len(empty_names)}개 비어 있음")


# TC-HISTORY-004 ~ 008
def test_history_004_edit_name_normal(driver):
    tc_id = "TC-HISTORY-004"
    page = ChatHistoryPage(driver)
    page.load()

    new_name = "테스트이름수정"
    page.rename_first_history(new_name)

    after = page.get_all_histories()[0].text.strip()
    assert after == new_name, format_error(tc_id, "정상 변경 실패", new_name, after)


def test_history_005_edit_name_special_characters(driver):
    tc_id = "TC-HISTORY-005"
    page = ChatHistoryPage(driver)
    page.load()

    new_name = "!!@@##$$^^"
    page.rename_first_history(new_name)

    after = page.get_all_histories()[0].text.strip()
    assert after == new_name, format_error(tc_id, "특수문자 저장 실패", new_name, after)


def test_history_006_edit_name_consonants(driver):
    tc_id = "TC-HISTORY-006"
    page = ChatHistoryPage(driver)
    page.load()

    new_name = "ㄱㄴㄷㄹㅁㅂㅅ"
    page.rename_first_history(new_name)

    after = page.get_all_histories()[0].text.strip()
    assert after == new_name, format_error(tc_id, "자음 저장 실패", new_name, after)


def test_history_007_edit_name_long_text(driver):
    tc_id = "TC-HISTORY-007"
    page = ChatHistoryPage(driver)
    page.load()

    long_name = "A" * 60
    page.rename_first_history(long_name)

    after = page.get_all_histories()[0].text.strip()
    assert len(after) <= 60, format_error(tc_id, "글자수 제한", "60자 이하", f"{len(after)}자")


def test_history_008_edit_name_blank(driver):
    tc_id = "TC-HISTORY-008"
    page = ChatHistoryPage(driver)
    page.load()

    page.rename_first_history("")

    try:
        save_button = driver.find_element(By.XPATH, "//button[normalize-space()='저장']")
        WebDriverWait(driver, 3).until_not(EC.element_to_be_clickable(save_button))
    except:
        pass


# TC-HISTORY-009-1
def test_history_009_1_delete_history(driver):
    tc_id = "TC-HISTORY-009-1"
    page = ChatHistoryPage(driver)
    page.load()

    target = page.get_all_histories()[0]
    target_name = target.text.strip()
    print(f"삭제 대상 히스토리: {target_name}")

    page.click_ellipsis_on_first_history()

    delete = page.wait.until(
        EC.element_to_be_clickable((By.XPATH, "//li[.='삭제']"))
    )
    delete.click()

    confirm = page.wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='삭제']"))
    )
    confirm.click()

    try:
        page.wait.until_not(
            EC.presence_of_element_located(
                (By.XPATH, f"//span[normalize-space()='{target_name}']")
            )
        )
    except TimeoutException:
        time.sleep(1.5)

    names_after = [h.text.strip() for h in page.get_all_histories()]

    assert target_name not in names_after, format_error(
        tc_id, "히스토리 삭제 실패", f"'{target_name}' 없음", f"{names_after}"
    )


# TC-HISTORY-009-2
def test_history_009_2_cancel_delete(driver):
    tc_id = "TC-HISTORY-009-2"
    page = ChatHistoryPage(driver)
    page.load()

    target = page.get_all_histories()[0]
    target_name = target.text.strip()

    page.click_ellipsis_on_first_history()

    delete = page.wait.until(
        EC.element_to_be_clickable((By.XPATH, "//li[contains(., '삭제')]"))
    )
    delete.click()

    cancel = page.wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='취소']"))
    )
    cancel.click()

    time.sleep(1)

    names_after = [h.text.strip() for h in page.get_all_histories()]
    assert target_name in names_after, format_error(
        tc_id,
        "삭제 취소 후 유지 실패",
        f"'{target_name}' 유지됨",
        f"{names_after}"
    )


# TC-HISTORY-010
def test_history_010_search_by_keyword(driver, created_history):
    tc_id = "TC-HISTORY-010"
    page = ChatHistoryPage(driver)
    time.sleep(1)

    page.click_search_sidebar()
    search_input = page.wait.until(
        EC.visibility_of_element_located(page.SEARCH_INPUT)
    )
    search_input.send_keys("TEST")


# TC-HISTORY-011
def test_history_011_search_clear_shows_all(driver, created_history):
    tc_id = "TC-HISTORY-011"
    page = ChatHistoryPage(driver)

    time.sleep(1)
    page.click_search_sidebar()

    search_input = page.wait.until(
        EC.visibility_of_element_located(page.SEARCH_INPUT)
    )

    search_input.send_keys("hi")

    page.wait.until(
        EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'hi')]"))
    )

    page.clear_search_input(search_input)
    time.sleep(1)

    count = len(page.get_all_histories())
    assert count > 0, f"{tc_id} | 검색어 제거 후 목록 미표시"


# TC-HISTORY-012
def test_history_012_search_no_results(driver, created_history):
    tc_id = "TC-HISTORY-012"
    page = ChatHistoryPage(driver)

    time.sleep(1)
    page.click_search_sidebar()

    search_input = page.wait.until(
        EC.visibility_of_element_located(page.SEARCH_INPUT)
    )

    search_input.clear()
    search_input.send_keys("테토녀")

    no_result = page.wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[contains(text(), '대화 내역이 없습니다')]")
        )
    )
    assert no_result.is_displayed(), format_error(tc_id, "결과 없음 표시", "표시됨", "표시 안됨")


# TC-HISTORY-013
def test_history_013_search_case_insensitive(driver, created_history):
    tc_id = "TC-HISTORY-013"
    page = ChatHistoryPage(driver)

    time.sleep(1)
    page.click_search_sidebar()

    search_input = page.wait.until(
        EC.visibility_of_element_located(page.SEARCH_INPUT)
    )
    search_input.clear()
    search_input.send_keys("test")

    result = page.wait.until(
        EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'TEST_')]"))
    )

    assert "TEST_" in result.text, format_error(
        tc_id, "대소문자 구분 없는 검색", "TEST_ 표시", "표시 안됨"
    )
