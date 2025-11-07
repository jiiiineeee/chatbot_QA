import time
from selenium.webdriver.support import expected_conditions as EC
from src.pages.file_upload_page import newChatPage
from src.utils.helpers import login

def test_NEWCHAT_015_multi_file_upload(driver):
    page = newChatPage(driver)

    login(driver)
    time.sleep(5)

    page.multi_upload_files()
    text = page.get_modal_text()
    time.sleep(5)
    
    assert len(text) > 0, (
    "\n[TC-FILEUPLOAD-003] "
    "오류: 파일 다중 업로드 불가 사유에 대해 에레메세지가 뜨지 않음\n"
    "예상결과: 파일 업로드 후 다중 업로드 불가 사유에 대한 에레메세지를 띄워야함.\n"
    f"실제결과: '{text}'" )

