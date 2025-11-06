import time
from selenium.webdriver.support import expected_conditions as EC
from src.pages.file_upload_page import newChatPage
from src.utils.helpers import login

def test_FILEUPLOAD_002_file_upload(driver):
    page = newChatPage(driver)

    login(driver)
    time.sleep(5)

    page.upload_file()
    page.enter_message()
    page.click_chat_submit()
    response = page.wait_for_response()

    assert len(response) > 0, (
    "\n[TC-FILEUPLOAD-002] "
    "오류: AI 답변이 표시되지 않음.\n"
    "예상결과: 파일 업로드 후 AI가 분석 결과 또는 안내 문구를 출력해야 함.\n"
    f"실제결과: '{response}'"
)
    time.sleep(10)
