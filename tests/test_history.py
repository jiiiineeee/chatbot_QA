from datetime import datetime
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException

from src.pages.history_page import ChatHistoryPage
from src.utils.helpers import format_error


# 새 히스토리 하나 생성하는 fixture
@pytest.fixture(scope="function")
def created_history(driver):
    page = ChatHistoryPage(driver)
    page.load()

    unique_message = f"TEST_{datetime.now().strftime('%m%d_%H%M%S')}"
    page.send_message(unique_message)
    page.wait_for_history_with_text(unique_message)

    return unique_message


# TC-HISTORY-001
def test_history_001_create_new_chat(driver):
    tc_id = "TC-HISTORY-001"
    page = ChatHistoryPage(driver)
    page.load()

    unique_text = f"TEST_{datetime.now().strftime('%m%d_%H%M%S')}"
    page.send_message(unique_text)

    page.wait_for_history_with_text(unique_text)

    histories = page.get_all_histories()
    top_text = histories[0].text.strip()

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
    assert len(histories) > 0, format_error(tc_id, "히스토리 존재", ">0", len(histories))

    histories[0].click()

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
    assert len(histories) > 0, format_error(tc_id, "히스토리 존재", ">0", len(histories))

    empty_names = [h for h in histories if not h.text.strip()]
    assert not empty_names, format_error(
        tc_id, "히스토리 이름 표시", "모두 있음", f"{len(empty_names)}개 비어 있음"
    )


# 이름 변경 묶음 (004~007)
def test_history_004_edit_name_normal(driver):
    tc_id = "TC-HISTORY-004"
    page = ChatHistoryPage(driver)
    page.load()

    new_name = "테스트이름수정"
    page.rename_first_history(new_name)

    after = page.get_all_histories()[0].text.strip()
    assert after == new_name, format_error(tc_id, "정상 변경 실패", new_name, after)


def test_history_005_edit_name_special(driver):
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


def test_history_007_edit_name_long(driver):
    tc_id = "TC-HISTORY-007"
    page = ChatHistoryPage(driver)
    page.load()

    long_name = "A" * 60
    page.rename_first_history(long_name)

    after = page.get_all_histories()[0].text.strip()
    assert len(after) <= 60, format_error(tc_id, "글자수 제한", "60자 이하", len(after))


# TC-HISTORY-008
def test_history_008_edit_name_blank(driver):
    tc_id = "TC-HISTORY-008"
    page = ChatHistoryPage(driver)
    page.load()

    page.rename_first_history("")

    save_button = WebDriverWait(driver, 5).until(
        EC.presence_of_element_located(page.SAVE_BUTTON)
    )

    assert not save_button.is_enabled(), format_error(
        tc_id, "공백 입력 시 저장 버튼 비활성화", "비활성", "활성됨"
    )


# TC-HISTORY-009-1 삭제
def test_history_009_1_delete_history(driver):
    tc_id = "TC-HISTORY-009-1"
    page = ChatHistoryPage(driver)
    page.load()

    target = page.get_all_histories()[0]

    page.click_ellipsis_on_first_history()

    delete = page.wait.until(EC.element_to_be_clickable((By.XPATH, "//li[.='삭제']")))
    delete.click()

    confirm = page.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='삭제']")))
    confirm.click()

    WebDriverWait(driver, 10).until(EC.staleness_of(target))


# # TC-HISTORY-009-2 삭제
def test_history_009_2_cancel_delete(driver):
    tc_id = "TC-HISTORY-009-2"
    page = ChatHistoryPage(driver)
    page.load()

    target = page.get_all_histories()[0]
    original_name = target.text.strip()

    page.click_ellipsis_on_first_history()

    delete = page.wait.until(EC.element_to_be_clickable((By.XPATH, "//li[contains(., '삭제')]")))
    delete.click()

    cancel = page.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='취소']")))
    cancel.click()

    WebDriverWait(driver, 10).until(EC.staleness_of(cancel))

    names = [h.text.strip() for h in page.get_all_histories()]
    assert original_name in names, format_error(tc_id, "삭제 취소 실패", original_name, names)


# TC-HISTORY-010 검색
def test_history_010_search(driver, created_history):
    page = ChatHistoryPage(driver)
    page.click_search_sidebar()

    search = page.wait.until(EC.visibility_of_element_located(page.SEARCH_INPUT))
    search.send_keys("TEST")

    results = page.wait.until(
        EC.presence_of_all_elements_located(page.CHAT_HISTORY)
    )
    assert len(results) > 0, "[TC-HISTORY-010] 검색 결과 없음"


# TC-HISTORY-011검색 초기화
def test_history_011_search_clear(driver, created_history):
    page = ChatHistoryPage(driver)
    page.click_search_sidebar()

    search = page.wait.until(EC.visibility_of_element_located(page.SEARCH_INPUT))
    search.send_keys("hi")

    page.wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'hi')]")))

    page.clear_search_input(search)

    assert len(page.get_all_histories()) > 0, "[TC-HISTORY-011] 검색 초기화 후 목록 없음"


# TC-HISTORY-012 검색 결과 없음
def test_history_012_search_no_results(driver, created_history):
    page = ChatHistoryPage(driver)
    page.click_search_sidebar()

    search = page.wait.until(EC.visibility_of_element_located(page.SEARCH_INPUT))
    search.clear()
    search.send_keys("테토녀")  

    no_result = page.wait.until(
        EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), '대화 내역이 없습니다')]"))
    )
    assert no_result.is_displayed()


# TC-HISTORY-013 대소문자 무시 검색
def test_history_013_search_case_insensitive(driver, created_history):
    page = ChatHistoryPage(driver)
    page.click_search_sidebar()

    search = page.wait.until(EC.visibility_of_element_located(page.SEARCH_INPUT))
    search.clear()
    search.send_keys("test")

    result = page.wait.until(
        EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'TEST_')]"))
    )

    assert "TEST_" in result.text
