import time
from selenium.webdriver.support import expected_conditions as EC
from src.pages.file_upload_page import newChatPage
from src.utils.helpers import login

def test_FILEUPLOAD_003_multi_file_upload(driver):
    page = newChatPage(driver)

    login(driver)
    time.sleep(5)

    page.multi_upload_files()
    time.sleep(5)
