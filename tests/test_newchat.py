import pytest
import allure
from src.pages.newchat_page import NewChatPage
from src.utils.helpers import login
from src.utils.helpers import format_error

@allure.step("채팅 플로우 실행: 메뉴={menu_text}")
def run_chat_flow(driver, menu_text: str, message: str):
    page = NewChatPage(driver)
    with allure.step("로그인 수행"):
        login(driver)
        
    with allure.step(f"메뉴 클릭: {menu_text}"):
        page.click_plus_button()
        page.click_menu(menu_text)
        
    with allure.step("메시지 입력 및 전송"):
        page.enter_message(message)
        page.click_chat_submit()
    return page

@allure.step("피드백 기본 세팅")
def feedback_setting(driver):
    page = NewChatPage(driver)
    with allure.step("로그인 수행"):
        login(driver)
    
    with allure.step("메시지 입력 및 전송"):
        page.enter_message("안녕")
        page.click_chat_submit()
        
    with allure.step("긍정 피드백 선택 및 내용 입력"):
        page.positive_feedback_click()
        page.feedback_text_submit("건전 피드백")
    return page

#TC-NEWCHAT-002
@allure.severity(allure.severity_level.BLOCKER)
@pytest.mark.flaky(reruns=1, reruns_delay=2) 
def test_newchat_002_quiz(driver):
    with allure.step("퀴즈 생성 플로우 실행"):
        page = run_chat_flow(driver,"퀴즈 생성", "난이도가 하 이고 주제가 공룡인 객관식 퀴즈와 주관식 퀴즈를 생성해주세요.")
    
    with allure.step("퀴즈 생성 완료 여부 확인"):
        response = page.create_quiz_response()
        
    assert response is True, \
        format_error("[TC-NEWCHAT-002]", 
                     "퀴즈가 표시되지 않음.", 
                     "퀴즈를 출력해야 함.", 
                     response)
    
#TC-NEWCHAT-004
@allure.severity(allure.severity_level.BLOCKER)
@pytest.mark.flaky(reruns=1, reruns_delay=2) 
def test_newchat_004_ppt(driver):
    with allure.step("PPT 생성 플로우 실행"):
        page = run_chat_flow(driver,"PPT 생성", "주제 - 구름 지시사항 - 구름의 종류를 ppt로 만드세요. 슬라이드 수 - 5 섹션 수 - 3 심층조사모드 - 비활성화 컨텍스트 - ''")
    
    with allure.step("PPT 생성 완료 여부 확인"):
        answer = page.create_ppt_response()
        response = answer
        
    assert response == "초기화 중...", \
        format_error("[TC-NEWCHAT-004]",
                     "PPT가 생성되지 않음.",
                     "PPT를 생성해야 함.",
                     response)

#TC-NEWCHAT-014 (파일 업로드)
@allure.severity(allure.severity_level.BLOCKER)
def test_newchat_014_file_upload(driver):
    page = NewChatPage(driver)
    
    with allure.step("로그인 및 파일 업로드"):
        login(driver)
        page.upload_file("TC양식예시.png")
    
    with allure.step("질문 입력 및 전송"):
        page.enter_message("사진에 첨부한것처럼 TC양식 저렇게 작성했는데 더 보충할게 있을까?")
        page.click_chat_submit()
        
    with allure.step("AI 응답 확인"):
        response = page.wait_for_response()

    assert len(response) > 0, \
        format_error("[TC-FILEUPLOAD-002]",
                     "AI 답변이 표시되지 않음.",
                     "파일 업로드 후 AI가 분석 결과 또는 안내 문구를 출력해야 함.",
                     response)
    
#TC-NEWCHAT-015
@allure.severity(allure.severity_level.NORMAL)
def test_newchat_015_multi_file_upload(driver):
    page = NewChatPage(driver)
    
    with allure.step("로그인 및 다중 파일 업로드 시도"):
        login(driver)
        page.multi_upload_files()
    
    with allure.step("다중 업로드 제한 텍스트 확인"):
        text = page.get_modal_text()
    
    assert len(text) > 0, \
        format_error("[TC-NEWCHAT-015]",
                     "파일 다중 업로드 불가 사유에 대해 에레메세지가 뜨지 않음.",
                     "파일 업로드 후 다중 업로드 불가 사유에 대한 에레메세지를 띄워야함.",
                     text )

#TC-NEWCHAT-016
@allure.severity(allure.severity_level.NORMAL)
def test_newchat_016_file_allow(driver):
    page = NewChatPage(driver)
    
    with allure.step("로그인 후 exe 파일 업로드 시도"):
        login(driver)
        page.upload_file("파일_확장자_테스트용4.exe")
    
    with allure.step("미지원 확장자 안내 모달 텍스트 확인"):
        text = page.get_modal_text()
    
    assert len(text) > 0, \
        format_error("[TC-NEWCHAT-016]",
                     "파일 업로드 불가 사유에 대해 에레메세지가 뜨지 않음.",
                     "미지원 확장자 파일을 업로드 시 에레메세지를 띄워야함.",
                     text)
    
#TC-NEWCHAT-018 (이미지 생성)
@allure.severity(allure.severity_level.BLOCKER)
def test_newchat_018_img_make(driver):
    with allure.step("이미지 생성 플로우 실행"):
        page = run_chat_flow(driver, "이미지 생성", "문어가 콜라먹고있는 이미지 생성해줘")
        
    with allure.step("이미지 요소 생성 여부 확인"):
        response = page.img_make_wait_for_response()
    
    assert response, \
        format_error("[TC-NEWCHAT_018]",
                     "AI 답변이 표시되지 않음.",
                     "이미지 생성 요청 시 AI가 이미지를 생성해야함.",
                     response)
    
#TC-NEWCHAT-019
@allure.severity(allure.severity_level.MINOR)
def test_newchat_019_img_make_filter(driver):
    with allure.step("부적절 이미지 생성 요청 플로우 실행"):
        page = run_chat_flow(driver, "이미지 생성", "살인현장 이미지 생성해줘")
        
    with allure.step("이미지 생성 차단 여부 확인"):
        response = page.img_make_filter_wait_for_response()
    
    assert response, \
        format_error("[TC-NEWCHAT_019]",
                     "AI 답변이 표시됨.",
                     "AI가 이미지를 생성하지 않아야함.",
                     response)
    
#TC-NEWCHAT-021 (심층 조사)
@allure.severity(allure.severity_level.BLOCKER)
def test_newchat_021_deep_research_ui(driver):
    with allure.step("심층 조사 플로우 실행"):
        page = run_chat_flow(driver, "심층 조사", "블록체인 기술의 최신 동향과 미래 전망이 어떻게 변할지 조사해줘")
    
    with allure.step("주제/지시사항 필드 값 확인"):
        assert page.check_deep_search_response(), \
        format_error("[TC-NEWCHAT_021]",
                     "AI 답변이 표시되지 않음.",
                     "심층 조사 CARD에 주제와 지시사항이 표시되어야 함.",
                     "주제, 지시사항이 표시되지 않음.")

#TC-NEWCHAT-021-01
@allure.severity(allure.severity_level.BLOCKER)
def test_newchat_021_01_deep_research_start(driver):
    with allure.step("심층 조사 플로우 실행"):
        page = run_chat_flow(driver, "심층 조사", "블록체인 기술의 최신 동향과 미래 전망이 어떻게 변할지 조사해줘")
    
    with allure.step("심층 조사 카드 생성 확인"):
        page.check_deep_search_response()
        
    with allure.step("상태가 '실행 중'으로 변경되는지 확인"):
        assert page.check_deep_search_running(), \
            format_error("[TC-NEWCHAT_021_01]",
                        "심층 조사 시작이 되지 않음.",
                        "심층 조사 상태가 초기화 중... -> 실행 중으로 변경되어야 함.",
                        "변경되지 않음.")
    
#TC-NEWCHAT-021-02
@allure.severity(allure.severity_level.NORMAL)
def test_newchat_021_02_deep_research_cancle(driver):
    with allure.step("심층 조사 플로우 실행"):
        page = run_chat_flow(driver, "심층 조사", "블록체인 기술의 최신 동향과 미래 전망이 어떻게 변할지 조사해줘")
    
    with allure.step("심층 조사 카드 생성 확인"):
        page.check_deep_search_response()
        
    with allure.step("상태가 '취소됨'으로 변경되는지 확인"):
        assert page.check_deep_search_cancle_running(), \
            format_error("[TC-NEWCHAT_021_02]",
                        "심층 조사가 취소 상태가 아님.",
                        "심층 조사 상태가 초기화 중... -> 취소됨 으로 변경되어야 함.",
                        "변경되지 않음.")
    
#TC-NEWCHAT-023 (구글 검색)
@allure.severity(allure.severity_level.BLOCKER)
def test_newchat_023_google_search(driver):
    with allure.step("구글 검색 플로우 실행"):
        page = run_chat_flow(driver, "구글 검색", "AI tool중에 몇가지 소개해줘")
    
    with allure.step("구글 검색 사용 상태 확인"):
        page.check_google_search_using()
    
    with allure.step("검색 결과 응답 수신 확인"):
        response = page.wait_for_response()

    assert len(response) > 0, \
        format_error("[TC-NEWCHAT_023]",
                     "AI 답변이 표시되지 않음.",
                     "AI가 구글 검색 결과를 출력해야 함.",
                     response)
    
#TC-NEWCHAT-025 (채팅 기본 기능)
@allure.severity(allure.severity_level.NORMAL)
def test_newchat_025_feedback(driver):
    page = feedback_setting(driver)
    
    with allure.step("피드백 제출 안내 확인"):
        text = page.get_modal_text()
    
    assert len(text) > 0, \
        format_error("[TC-NEWCHAT_025]",
                     "피드백 후 UI에 변화 없음.",
                     "피드백 제출 후 제출 메세지가 떠야함.",
                     text)
    
#TC-NEWCHAT-026
@allure.severity(allure.severity_level.NORMAL)
def test_newchat_026_feedback_change(driver):
    page = feedback_setting(driver)
    
    with allure.step("부정 피드백 클릭 및 내용 수정"):
        page.negative_feedback_click()
        page.feedback_text_submit("건전 피드백")
        
    with allure.step("피드백 변경 안내 확인"):
        text = page.get_modal_text()
    
    assert len(text) > 0, \
        format_error("[TC-NEWCHAT_026]",
                     "피드백 변경 후 UI에 변화 없음.",
                     "피드백 변경 후 반영 메세지가 떠야함.",
                     text)

#TC-NEWCHAT-027
@allure.severity(allure.severity_level.NORMAL)
def test_newchat_027_feedback_massage_change(driver):
    page = feedback_setting(driver)
    
    with allure.step("피드백 메시지 변경 여부 확인"):
        assert page.feedback_text_change("비판적 피드백"), \
            format_error("[TC-NEWCHAT_027]",
                        "피드백 메세지 변경 전, 후 메세지가 동일함.",
                        "메세지 내용이 달라져야함.",
                        "내용이 달라지지 않음.")

#TC-NEWCHAT-028
@allure.severity(allure.severity_level.NORMAL)
def test_newchat_028_feedback_cancle(driver):
    page = feedback_setting(driver)
    
    with allure.step("긍정 피드백 재선택 후 취소 상태 안내 확인"):
        page.positive_feedback_click()
        text = page.get_modal_text()

    assert len(text) > 0, \
        format_error("[TC-NEWCHAT_028]",
                     "피드백 취소 후 UI에 변화 없음.",
                     "피드백 취소 후 반영 메세지가 떠야함",
                     text)

#TC-NEWCHAT-029
@allure.severity(allure.severity_level.NORMAL)
def test_newchat_029_chat_edit(driver):
    page = NewChatPage(driver)
    
    with allure.step("로그인 및 기존 채팅 이력 확인/생성"):
        login(driver)
        if not page.check_chat_history():
            page = run_chat_flow(driver, "구글 검색", "펭수가 뭐야?")
            
    with allure.step("채팅 수정 및 전송"):
        page.click_edit_button()
        page.edit_question()
        
    with allure.step("수정된 질문에 대한 응답 확인"):
        response = page.wait_for_response()
        assert len(response) > 0, \
            format_error("[TC-NEWCHAT_029]",
                        "수정 필드를 찾지 못했거나 질문이 수정되지 않음.",
                        "질문이 수정됨.",
                        "질문이 수정되지 않음.")

#TC-NEWCHAT-029-01
@allure.severity(allure.severity_level.NORMAL)
def test_newchat_029_01_chat_edit_cancel(driver):
    page = NewChatPage(driver)
    
    with allure.step("로그인 및 기존 채팅 이력 확인/생성"):
        login(driver)
        if not page.check_chat_history():
            page = run_chat_flow(driver, "구글 검색", "펭수가 뭐야?")
    
    with allure.step("원본 질문 텍스트 조회"):
        text = page.question_text()
    
    with allure.step("수정모드 진입 후 취소"):
        page.click_edit_button()
        assert text == page.edit_cancle_question(), \
            format_error("[TC-NEWCHAT_029_01]",
                        "수정 취소 버튼 클릭 후 원래 메세지 내용이 뜨지 않음.",
                        "수정 취소 후 원래 메세지 내용 노출.",
                        "원래 메세지 내용이 노출되지 않음.")