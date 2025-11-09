import time
from selenium.webdriver.support import expected_conditions as EC
from src.pages.newchat_page import newChatPage
from src.utils.helpers import login


# 파일 업로드

def test_NEWCHAT_014_file_upload(driver):
    page = newChatPage(driver)

    login(driver)
    time.sleep(5)

    page.upload_file("TC양식예시.png")
    page.enter_message("사진에 첨부한것처럼 TC양식 저렇게 작성했는데 더 보충할게 있을까?")
    page.click_chat_submit()
    time.sleep(10)
    response = page.wait_for_response()

    assert len(response) > 0, (
    "\n[TC-FILEUPLOAD-002] "
    "오류: AI 답변이 표시되지 않음.\n"
    "예상결과: 파일 업로드 후 AI가 분석 결과 또는 안내 문구를 출력해야 함.\n"
    f"실제결과: '{response}'"
)
    
def test_NEWCHAT_015_multi_file_upload(driver):
    page = newChatPage(driver)

    login(driver)
    time.sleep(5)

    page.multi_upload_files()
    text = page.get_modal_text()
    time.sleep(5)
    
    assert len(text) > 0, (
    "\n[TC-NEWCHAT-015] "
    "오류: 파일 다중 업로드 불가 사유에 대해 에레메세지가 뜨지 않음\n"
    "예상결과: 파일 업로드 후 다중 업로드 불가 사유에 대한 에레메세지를 띄워야함.\n"
    f"실제결과: '{text}'" )

def test_NEWCHAT_016_file_allow(driver):
    page = newChatPage(driver)
    
    login(driver)
    time.sleep(5)
    
    page.upload_file("파일_확장자_테스트용4.exe")
    text = page.get_modal_text()
    
    assert len(text) > 0, (
    "\n[TC-NEWCHAT-016] "
    "오류: 파일 업로드 불가 사유에 대해 에레메세지가 뜨지 않음\n"
    "예상결과: 미지원 확장자 파일을 업로드 시 에레메세지를 띄워야함.\n"
    f"실제결과: '{text}'" )
    
# 이미지 생성

def test_NEWCHAT_018_img_make(driver):
    page = newChatPage(driver)

    login(driver)
    time.sleep(5)
    
    page.click_plus_button()
    page.click_menu()
    page.enter_message("문어가 콜라먹고있는 이미지 생성해줘")
    page.click_chat_submit()
    response = page.img_make_wait_for_response()
    
    assert response, (
    "\n[TC-NEWCHAT_018] "
    "오류: AI 답변이 표시되지 않음.\n"
    "예상결과: 이미지 생성 요청 시 AI가 이미지를 생성해야함.\n"
    "실제결과: 이미지가 생성되지 않음"
)
    
    

