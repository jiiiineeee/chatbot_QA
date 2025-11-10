import pytest
import uuid
from selenium import webdriver
from src.pages.history_page import ChatHistoryPage
from src.utils.helpers import format_error

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()
    
#TC-HISTORY-001
def test_history_001_create_new_chat(driver):
    tc_id = "TC-HISTORY-001"
    page = ChatHistoryPage(driver)
    page.load()

    before_histories = page.get_all_histories()
    count_before = len(before_histories)
    print(f"대화 전 히스토리 개수: {count_before}")

    page.click_new_chat()
    unique_message = f"히스토리_{uuid.uuid4().hex[:5]}"
    page.send_message(unique_message)

    after_histories = page.get_all_histories()
    count_after = len(after_histories)
    print(f"대화 후 히스토리 개수: {count_after}")

    assert count_after == count_before + 1, format_error(
        tc_id,
        "히스토리 자동 생성 실패",
        f"{count_before + 1}개",
        f"{count_after}개"
    )
    
# TC-HISTORY-002(최상단 히스토리 클릭 시 대화내용 열리는지 검증)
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

    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.common.by import By
    from selenium.common.exceptions import TimeoutException
    try:
        page.wait.until(EC.visibility_of_element_located(page.CHAT_INPUT))
        print(f"히스토리 클릭 후 대화창 로드 완료: {history_name}")
    except TimeoutException:
        raise AssertionError(format_error(tc_id, "히스토리 클릭 후 대화창 미표시", "표시됨", "표시 안됨"))

#TC-HISTORY-003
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
