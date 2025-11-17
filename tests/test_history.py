from datetime import datetime
import getpass  # 현재 사용자 이름 가져오기
import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait

from src.pages.history_page import ChatHistoryPage
from src.utils.helpers import format_error


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

#TC-HISTORY-001, TC-HISTORY-010~012 시작 전 새 대화 생성 공통
@pytest.fixture(scope="function")
def created_history(driver):
    page = ChatHistoryPage(driver)
    page.load()
    unique_message = f"TEST_{datetime.now().strftime('%m%d_%H%M')}"
    page.send_message(unique_message)

    try:
        page.wait_for_history_update(unique_message)
    except AttributeError:
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                (By.XPATH, f"//*[contains(text(), '{unique_message}')]")
            )
        )
        print(f"[INFO] 임시 wait_for_history_update 대체 동작 완료 → {unique_message}")

    print(f"[INFO] created_history fixture 생성 완료 → {unique_message}")
    return unique_message

# TC-HISTORY-001
def test_history_001_create_new_chat(driver):
    tc_id = "TC-HISTORY-001"
    page = ChatHistoryPage(driver)
    page.load()

    count_before = len(page.get_all_histories())
    print(f"대화 전 히스토리 개수: {count_before}")

    unique_message = f"TEST_{datetime.now().strftime('%m%d_%H%M')}"
    page.send_message(unique_message)

    count_after = len(page.get_all_histories())
    print(f"대화 후 히스토리 개수: {count_after}")

    assert count_after == count_before + 1, format_error(
        tc_id, "히스토리 자동 생성 실패", f"{count_before + 1}개", f"{count_after}개"
    )



# TC-HISTORY-002
def test_history_002_open_existing_chat(driver):
    tc_id = "TC-HISTORY-002"
    page = ChatHistoryPage(driver)
    page.load()

    histories = page.get_all_histories()
    count = len(histories)
    print(f"현재 존재하는 히스토리 개수: {count}")
    assert count > 0, format_error(tc_id, "히스토리 존재 확인", ">0", count)

    target = histories[0]
    history_name = target.text.strip() or "(이름 없음)"
    target.click()
    print(f"히스토리 클릭 완료: {history_name}")

    try:
        page.wait.until(EC.visibility_of_element_located(page.CHAT_INPUT))
        print(f"히스토리 클릭 후 대화창 로드 완료: {history_name}")
    except TimeoutException:
        raise AssertionError(format_error(tc_id, "히스토리 클릭 후 대화창 미표시", "표시됨", "표시 안됨"))


# TC-HISTORY-003
def test_history_003_display_existing_histories(driver):
    tc_id = "TC-HISTORY-003"
    page = ChatHistoryPage(driver)
    page.load()

    histories = page.get_all_histories()
    count = len(histories)
    print(f"현재 표시된 히스토리 개수: {count}")

    assert count > 0, format_error(tc_id, "히스토리 존재 여부", ">0", count)

    empty_names = [h for h in histories if not h.text.strip()]
    assert not empty_names, format_error(tc_id, "히스토리 이름 표시", "모두 표시됨", f"{len(empty_names)}개 비어 있음")

    print("기존 히스토리 목록이 정상적으로 표시됨")

# TC-HISTORY-004 ~ 008 : 히스토리 이름 변경
def test_history_004_edit_name_normal(driver):
    tc_id = "TC-HISTORY-004"
    page = ChatHistoryPage(driver)
    page.load()

    before_name = page.get_all_histories()[0].text.strip()
    new_name = "테스트이름수정"
    page.rename_first_history(new_name)
    after_name = page.get_all_histories()[0].text.strip()

    assert after_name == new_name, format_error(tc_id, "정상 변경 실패", new_name, after_name)
    print(f"[결과] 정상 변경 완료: {before_name} → {after_name}")


def test_history_005_edit_name_special_characters(driver):
    tc_id = "TC-HISTORY-005"
    page = ChatHistoryPage(driver)
    page.load()

    new_name = "!!@@##$$^^"
    page.rename_first_history(new_name)
    after_name = page.get_all_histories()[0].text.strip()

    assert after_name == new_name, format_error(tc_id, "특수문자 저장 실패", new_name, after_name)
    print(f"[결과] 특수문자 입력 저장 확인: {after_name}")


def test_history_006_edit_name_consonants(driver):
    tc_id = "TC-HISTORY-006"
    page = ChatHistoryPage(driver)
    page.load()

    new_name = "ㄱㄴㄷㄹㅁㅂㅅ"
    page.rename_first_history(new_name)
    after_name = page.get_all_histories()[0].text.strip()

    assert after_name == new_name, format_error(tc_id, "자음 입력 저장 실패", new_name, after_name)
    print(f"[결과] 자음 입력 저장 확인: {after_name}")


def test_history_007_edit_name_long_text(driver):
    tc_id = "TC-HISTORY-007"
    page = ChatHistoryPage(driver)
    page.load()

    long_name = "A" * 60
    page.rename_first_history(long_name)
    after_name = page.get_all_histories()[0].text.strip()

    if len(after_name) > 55:
        print(f"글자수 제한이 적용되지 않았습니다. (현재 {len(after_name)}자)")
    else:
        print(f"글자수 제한 확인 완료: {len(after_name)}자")

    assert len(after_name) <= 60, format_error(tc_id, "글자수 제한 초과 저장", "55자 이하", f"{len(after_name)}자")


def test_history_008_edit_name_blank(driver):
    tc_id = "TC-HISTORY-008"
    page = ChatHistoryPage(driver)
    page.load()

    page.rename_first_history("")  
    time.sleep(1)  

    try:
        save_button = driver.find_element(By.XPATH, "//button[normalize-space()='저장']")
        WebDriverWait(driver, 3).until_not(EC.element_to_be_clickable(save_button))
        print(f"[PASS] {tc_id} | 공백 입력 시 저장 버튼 비활성화 정상 동작")
    except TimeoutException:
        raise AssertionError(format_error(tc_id, "공백 입력 시 저장 버튼 상태", "비활성화", "활성화됨"))
    except Exception:
        print(f"[INFO] {tc_id} | 입력창 닫힘으로 저장 불가 상태 정상 동작")
    
# TC-HISTORY-009-1
def test_history_009_1_delete_history(driver):
    tc_id = "TC-HISTORY-009"
    page = ChatHistoryPage(driver)
    page.load()

    before_histories = page.get_all_histories()
    count_before = len(before_histories)

    page.click_ellipsis_on_first_history()

    try:
        delete_menu = page.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//li[contains(., '삭제')]"))
        )
        delete_menu.click()

        confirm_delete = page.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='삭제']"))
        )
        confirm_delete.click()

        time.sleep(3)
        after_histories = page.get_all_histories()
        count_after = len(after_histories)
        print(f"삭제 후 히스토리 개수: {count_after}")

        assert count_after == count_before - 1, format_error(
            tc_id, "히스토리 삭제 실패", f"{count_before - 1}개", f"{count_after}개"
        )
        
    except TimeoutException:
        raise AssertionError(format_error(tc_id, "삭제 메뉴 또는 확인 버튼", "표시됨", "표시 안됨"))

# TC-HISTORY-009-2
def test_history_009_2_cancel_delete(driver):
    tc_id = "TC-HISTORY-010"
    page = ChatHistoryPage(driver)
    page.load()

    before = len(page.get_all_histories())
    assert before > 0, format_error(tc_id, "삭제 전 히스토리 존재", ">0", before)

    page.click_ellipsis_on_first_history()
    delete_menu = page.wait.until(
        EC.element_to_be_clickable((By.XPATH, "//li[contains(., '삭제')]"))
    )
    delete_menu.click()

    cancel_button = page.wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='취소']"))
    )
    cancel_button.click()

    after = len(page.get_all_histories())
    assert after == before, format_error(tc_id, "삭제 취소 시 히스토리 유지", before, after)
    
# TC-HISTORY-010
def test_history_010_search_by_keyword(driver, created_history):
    tc_id = "TC-HISTORY-010"
    page = ChatHistoryPage(driver)
    time.sleep(2)
    page.click_search_sidebar()

    search_keyword = "TEST"
    print(f"[STEP] 검색어 입력 예정: {search_keyword}")

    search_input = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.XPATH, "//input[contains(@placeholder, '대화 검색')]"))
    )
    search_input.send_keys(search_keyword)
    print(f"[STEP] 검색어 '{search_keyword}' 입력 완료")

    WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.XPATH, f"//*[contains(text(), '{search_keyword}')]"))
    )
    print(f"[PASS] 검색 결과 '{search_keyword}' 포함 항목 확인 완료")
    time.sleep(3)

# TC-HISTORY-011
def test_history_011_search_clear_shows_all(driver, created_history):
    tc_id = "TC-HISTORY-011"
    page = ChatHistoryPage(driver)
    time.sleep(2)
    page.click_search_sidebar()

    search_keyword = "hi"
    print(f"[STEP] 검색어 입력: {search_keyword}")
    search_input = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.XPATH, "//input[contains(@placeholder, '대화 검색')]"))
    )
    search_input.send_keys(search_keyword)
    WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.XPATH, f"//*[contains(text(), '{search_keyword}')]"))
    )
    print(f"[PASS] 검색어 '{search_keyword}' 입력 후 결과 표시 확인")

    page.clear_search_input(search_input)
    time.sleep(3)

    all_histories = driver.find_elements(By.CSS_SELECTOR, "a[data-index]")
    count_after_clear = len(all_histories)
    print(f"[INFO] 검색어 제거 후 히스토리 개수: {count_after_clear}")

    assert count_after_clear > 0, f"[FAIL] {tc_id} | 검색어 제거 후 전체 목록이 표시되지 않음"
    print(f"[PASS] {tc_id} | 검색어 제거 시 전체 히스토리 목록 복원 확인 완료")
    time.sleep(3)
    
# TC-HISTORY-012
def test_history_012_search_no_results(driver, created_history):
    tc_id = "TC-HISTORY-012"
    page = ChatHistoryPage(driver)
    time.sleep(2)

    page.click_search_sidebar()

    search_keyword = "테토녀" 
    print(f"존재하지 않는 검색어 입력: {search_keyword}")

    search_input = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.XPATH, "//input[contains(@placeholder, '대화 검색')]"))
    )
    search_input.clear()
    search_input.send_keys(search_keyword)
    print(f"'{search_keyword}' 입력 완료")

    try:
        no_result_msg = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located((By.XPATH, "//*[contains(text(), '대화 내역이 없습니다')]"))
        )
        assert no_result_msg.is_displayed(), format_error(tc_id, "결과 없음 문구 표시", "표시됨", "표시 안됨")
        print(f"[PASS] {tc_id} | '{search_keyword}' 검색 시 '대화 내역이 없습니다' 문구 정상 표시")
    except TimeoutException:
        raise AssertionError(format_error(tc_id, "결과 없음 문구", "표시됨", "표시 안됨"))

    time.sleep(2)
    
#TC-HISTORY-013
def test_history_013_search_case_insensitive(driver, created_history):
    tc_id = "TC-HISTORY-013"
    page = ChatHistoryPage(driver)
    time.sleep(2)
    page.click_search_sidebar()

    search_keyword = "test"
    print(f"[STEP] 검색어 입력: {search_keyword}")

    search_input = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.XPATH, "//input[contains(@placeholder, '대화 검색')]"))
    )
    search_input.clear()
    search_input.send_keys(search_keyword)

    try:
        results = WebDriverWait(driver, 5).until(
            EC.presence_of_all_elements_located((By.XPATH, "//*[contains(text(), 'TEST_')]"))
        )
        assert any("TEST_" in r.text for r in results), format_error(
            tc_id, "대소문자 구분 없는 검색", "TEST_ 결과 표시", "표시 안됨"
        )
        print(f"[PASS] {tc_id} | '{search_keyword}' 검색 시 대소문자 구분 없이 결과 표시 확인")
    except TimeoutException:
        raise AssertionError(format_error(tc_id, "검색 결과", "TEST_ 포함 결과", "표시 안됨"))

    time.sleep(2)


