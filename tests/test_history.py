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

