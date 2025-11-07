import os
import time
import pytest
from src.pages.agent_page import AgentPage
from src.pages.my_agent_page import MyAgentPage
from src.utils.helpers import login, format_error


def TCID(num):
    return f"TC-AGENT-{str(num).zfill(3)}"


def test_agent_001_check_default_agents(driver):
    tcid = TCID(1)
    login(driver)
    time.sleep(0.5)

    agent_page = AgentPage(driver)
    agent_page.load()

    all_data = agent_page.get_all_agent_card_data()

    assert len(all_data) >= 3, \
        format_error(tcid, "에이전트가 3개 미만으로 로드됨",
                     "최소 3개 이상의 에이전트 카드", f"총 {len(all_data)}개")

    all_titles = [item['title'] for item in all_data]

    found_native = any("네이티브 영어 번역 코치" in title for title in all_titles)
    found_saengibu = any("생기부 작성 AI 도우미" in title for title in all_titles)
    found_elice = any("엘리스 온보딩 챗봇" in title for title in all_titles)

    assert found_native, \
        format_error(tcid, "기본 에이전트 '네이티브 영어 번역 코치' 미발견",
                     "'네이티브 영어 번역 코치'가 목록에 포함", "미포함")

    assert found_saengibu, \
        format_error(tcid, "기본 에이전트 '생기부 작성 AI 도우미' 미발견",
                     "'생기부 작성 AI 도우미'가 목록에 포함", "미포함")

    assert found_elice, \
        format_error(tcid, "기본 에이전트 '엘리스 온보딩 챗봇' 미발견",
                     "'엘리스 온보딩 챗봇'가 목록에 포함", "미포함")




def test_my_agent_002_1_edit_interaction(driver):
    tcid = TCID(2)
    login(driver)
    time.sleep(0.5)

    agent_name = f"TC-002 Agent {int(time.time())}"
    _create_agent_with_all_features(driver, agent_name)

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    agent_builder_page = my_agent_page.click_edit_agent_by_title(agent_name)

    agent_builder_page.wait_for_form_to_load()
    assert agent_builder_page.is_update_button_displayed(), \
        format_error(tcid, "[수정] '수정' 버튼 클릭 후 'Update' 버튼이 있는 페이지로 이동하지 않음",
                     "'Update' 버튼 표시됨", "표시되지 않음")

def test_my_agent_002_2_delete_interaction(driver):
    tcid = TCID(2)
    agent_name = f"TC-002 Delete Test {int(time.time())}"

    login(driver)
    time.sleep(0.5)
    _create_agent_with_all_features(driver, agent_name)

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    my_agent_page.click_delete_agent_by_title(agent_name)

    assert my_agent_page.is_delete_modal_displayed(), \
        format_error(tcid, "[삭제] '삭제' 버튼 클릭 후 '에이전트 삭제' 모달이 표시되지 않음",
                     "'에이전트 삭제' 모달 표시됨", "표시되지 않음")

    my_agent_page.click_delete_modal_delete_button()

    assert my_agent_page.wait_for_delete_modal_to_disappear(), \
        format_error(tcid, "[삭제] 모달의 '삭제' 버튼 클릭 후 모달이 사라지지 않음",
                     "모달 사라짐", "사라지지 않음")

    time.sleep(2)

    all_data = my_agent_page.get_all_my_agent_card_data()
    all_titles = [item['title'] for item in all_data]

    assert agent_name not in all_titles, \
        format_error(tcid, "[삭제] 에이전트 삭제 후 목록에 여전히 존재함",
                     f"'{agent_name}'이(가) 목록에 없음", f"'{agent_name}'이(가) 목록에 존재함")

def test_my_agent_007_create_button_disabled(driver):
    tcid = TCID(7)
    login(driver)
    time.sleep(0.5)

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    agent_builder_page = my_agent_page.click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    assert not agent_builder_page.is_create_button_enabled(), \
        format_error(tcid, "'Name' 필드가 비어있음에도 '만들기' 버튼이 활성화됨",
                     "버튼이 비활성화(disabled) 상태", "활성화(enabled) 상태")


def test_my_agent_008_create_button_and_modal(driver):
    tcid = TCID(8)
    login(driver)
    time.sleep(0.5)

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    agent_builder_page = my_agent_page.click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    agent_builder_page.enter_name("My Test Agent")
    agent_builder_page.enter_rules("Test Rules")

    agent_builder_page.trigger_blur() # 입력만 하고 커서 유지시, 만들기 버튼 enable 되지 않아 추가
    time.sleep(2) # 자동 저장 기다리기 위해 추가

    assert agent_builder_page.is_create_button_enabled(), \
        format_error(tcid, "필수 항목(Name, Rules) 입력 후에도 '만들기' 버튼이 비활성화됨",
                     "버튼이 활성화(enabled) 상태", "비활성화(disabled) 상태")

    agent_builder_page.click_create_button()

    assert agent_builder_page.is_public_settings_modal_displayed(), \
        format_error(tcid, "'만들기' 버튼 클릭 후 '공개 설정' 모달이 표시되지 않음",
                     "'공개 설정' 모달 표시됨", "표시되지 않음")


def test_my_agent_009_modal_cancel(driver):
    tcid = TCID(9)
    test_agent_name = "My Test Agent"

    login(driver)
    time.sleep(0.5)

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    agent_builder_page = my_agent_page.click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    # TC-008의 절차 반복 (모달 띄우기)
    agent_builder_page.enter_name(test_agent_name)
    agent_builder_page.enter_rules("Test Rules")
    agent_builder_page.trigger_blur()
    time.sleep(2)
    agent_builder_page.wait_for_create_button_to_be_enabled()
    agent_builder_page.click_create_button()

    assert agent_builder_page.is_public_settings_modal_displayed(), \
        format_error(tcid, "테스트 전제 조건 실패: '공개 설정' 모달이 열리지 않음",
                     "모달 표시됨", "표시되지 않음")

    agent_builder_page.click_modal_cancel_button()

    assert agent_builder_page.wait_for_modal_to_disappear(), \
        format_error(tcid, "모달 '취소' 버튼 클릭 후, 모달이 사라지지 않음",
                     "모달 사라짐", "모달이 계속 표시됨")

    assert agent_builder_page.is_draft_badge_displayed(), \
        format_error(tcid, "모달 '취소' 후, 생성 페이지에 머무르지 않음 (Draft 배지 없음)",
                     "'Draft' 배지가 계속 표시됨", "표시되지 않음")

    current_name = agent_builder_page.get_name_input_value()
    assert current_name == test_agent_name, \
        format_error(tcid, "모달 '취소' 후, 'Name' 필드의 값이 유지되지 않음",
                     f"Name: '{test_agent_name}'", f"Name: '{current_name}'")


def test_my_agent_011_validate_name_required(driver):
    tcid = TCID(11)
    login(driver)
    time.sleep(0.5)

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    agent_builder_page = my_agent_page.click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    agent_builder_page.enter_description("Test Description")
    agent_builder_page.enter_rules("Test Rules")
    agent_builder_page.trigger_blur()
    time.sleep(2)

    assert not agent_builder_page.is_create_button_enabled(), \
        format_error(tcid, "'Name' 필드가 비어있음에도 '만들기' 버튼이 활성화됨",
                     "버튼이 비활성화(disabled) 상태", "활성화(enabled) 상태")


def test_my_agent_012_validate_rules_required(driver):
    tcid = TCID(12)
    login(driver)
    time.sleep(0.5)

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    agent_builder_page = my_agent_page.click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    agent_builder_page.enter_name("Test Name")
    agent_builder_page.enter_description("Test Description")
    agent_builder_page.trigger_blur()
    time.sleep(2)

    assert not agent_builder_page.is_create_button_enabled(), \
        format_error(tcid, "'Rules' 필드가 비어있음에도 '만들기' 버튼이 활성화됨",
                     "버튼이 비활성화(disabled) 상태", "활성화(enabled) 상태")


def test_my_agent_013_preview_realtime_ui(driver):
    tcid = TCID(13)
    test_name = "My Preview Name"
    test_desc = "My Preview Desc"
    test_starter = "My Preview Starter"

    login(driver)
    time.sleep(0.5)

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    agent_builder_page = my_agent_page.click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    agent_builder_page.enter_name(test_name)
    agent_builder_page.enter_description(test_desc)
    agent_builder_page.enter_conversation_starter(0, test_starter)
    agent_builder_page.trigger_blur()
    time.sleep(0.5)

    preview_name = agent_builder_page.get_preview_name()
    assert preview_name == test_name, \
        format_error(tcid, "Preview 'Name'이 실시간 반영되지 않음",
                     f"'{test_name}'", f"'{preview_name}'")

    preview_desc = agent_builder_page.get_preview_description()
    assert preview_desc == test_desc, \
        format_error(tcid, "Preview 'Description'이 실시간 반영되지 않음",
                     f"'{test_desc}'", f"'{preview_desc}'")

    assert agent_builder_page.is_preview_starter_displayed(test_starter), \
        format_error(tcid, "Preview 'Starting Conversation'이 실시간 반영되지 않음",
                     f"'{test_starter}' 예시 버튼 표시", "표시되지 않음")

def test_my_agent_014_add_single_starter(driver):
    tcid = TCID(14)
    login(driver)
    time.sleep(0.5)

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    agent_builder_page = my_agent_page.click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    agent_builder_page.enter_conversation_starter(0, "Hello")
    agent_builder_page.trigger_blur()

    assert agent_builder_page.get_conversation_starter_element(1) is not None, \
        format_error(tcid, "첫 번째 시작 대화 입력 후, 두 번째 입력창이 생성되지 않음",
                     "두 번째 입력창(index 1)이 DOM에 존재", "존재하지 않음")


def test_my_agent_015_add_multiple_starters(driver):
    tcid = TCID(15)
    login(driver)
    time.sleep(0.5)

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    agent_builder_page = my_agent_page.click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    starters = ["Test 1", "Test 2", "Test 3", "Test 4"]

    for i, text in enumerate(starters):
        agent_builder_page.enter_conversation_starter(i, text)
        agent_builder_page.trigger_blur()

        if i < len(starters) - 1:
            next_index = i + 1
            assert agent_builder_page.get_conversation_starter_element(next_index) is not None, \
                format_error(tcid, f"'{text}' 입력 후, {next_index}번째 입력창이 생성되지 않음",
                             f"{next_index}번째 입력창 DOM에 존재", "존재하지 않음")

    assert agent_builder_page.get_conversation_starter_element(4) is None, \
        format_error(tcid, "시작 대화를 4개 입력했으나, 5번째 입력창이 생성됨",
                     "5번째 입력창(index 4)이 DOM에 존재하지 않음", "존재함")


def test_my_agent_016_delete_starter(driver):
    tcid = TCID(16)
    login(driver)
    time.sleep(0.5)

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()
    time.sleep(0.5)
    agent_builder_page = my_agent_page.click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    agent_builder_page.enter_conversation_starter(0, "Hello")
    agent_builder_page.trigger_blur()
    agent_builder_page.enter_conversation_starter(1, "Test 2")
    agent_builder_page.trigger_blur()

    agent_builder_page.click_delete_starter_button(0)

    assert agent_builder_page.wait_for_starter_count_to_be(2), \
        format_error(tcid, "항목 삭제 후, DOM이 갱신되지 않음 (index 1이 사라지지 않음)",
                     "index 1 입력창이 DOM에서 사라짐", "DOM에 계속 존재함")

    first_item_text = agent_builder_page.get_starter_input_element_by_index(0).get_attribute("value")

    assert first_item_text == "Test 2", \
        format_error(tcid, "첫 번째 항목('Hello') 삭제 후, 두 번째 항목('Test 2')이 0번이 되지 않음",
                     "0번 항목의 값이 'Test 2'여야 함", f"'{first_item_text}'임")

def test_my_agent_017_save_and_verify_all_settings(driver):
    tcid = TCID(17)
    agent_name = f"TC-017 Agent {int(time.time())}"
    agent_desc = "TC-017 Description"
    agent_rules = "TC-017 Rules"
    starter_1 = "Starter 1"
    starter_2 = "Starter 2"

    login(driver)
    time.sleep(0.5)

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    agent_builder_page = my_agent_page.click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    agent_builder_page.enter_name(agent_name)
    agent_builder_page.enter_description(agent_desc)
    agent_builder_page.enter_rules(agent_rules)

    agent_builder_page.enter_conversation_starter(0, starter_1)
    agent_builder_page.trigger_blur()
    agent_builder_page.enter_conversation_starter(1, starter_2)

    agent_builder_page.click_web_search_toggle()
    agent_builder_page.click_web_browsing_toggle()
    agent_builder_page.click_image_generation_toggle()
    agent_builder_page.click_code_execution_toggle()

    agent_builder_page.trigger_blur()


    agent_builder_page.wait_for_create_button_to_be_enabled()
    agent_builder_page.click_create_button()
    assert agent_builder_page.is_public_settings_modal_displayed(), \
        format_error(tcid, "생성 전제 조건 실패: '공개 설정' 모달이 열리지 않음", "모달 표시됨", "표시되지 않음")

    agent_builder_page.click_modal_save_button()
    assert agent_builder_page.wait_for_modal_to_disappear(), \
        format_error(tcid, "생성 전제 조건 실패: '저장' 클릭 후 모달이 사라지지 않음", "모달 사라짐", "사라지지 않음")


    my_agent_page.load()
    time.sleep(2)
    edit_page = my_agent_page.click_edit_agent_by_title(agent_name)
    edit_page.wait_for_form_to_load()

    assert edit_page.get_name_input_value() == agent_name, \
        format_error(tcid, "Name 값이 저장되지 않음", agent_name, edit_page.get_name_input_value())

    assert edit_page.get_starter_input_element_by_index(0).get_attribute("value") == starter_1, \
        format_error(tcid, "첫 번째 Starter 값이 저장되지 않음", starter_1,
                     edit_page.get_starter_input_element_by_index(0).get_attribute("value"))

    assert edit_page.get_starter_input_element_by_index(1).get_attribute("value") == starter_2, \
        format_error(tcid, "두 번째 Starter 값이 저장되지 않음", starter_2,
                     edit_page.get_starter_input_element_by_index(1).get_attribute("value"))

    assert edit_page.is_web_search_toggle_selected(), \
        format_error(tcid, "Web Search 토글이 저장되지 않음", "True", "False")

    assert edit_page.is_web_browsing_toggle_selected(), \
        format_error(tcid, "Web Browsing 토글이 저장되지 않음", "True", "False")

    assert edit_page.is_image_generation_toggle_selected(), \
        format_error(tcid, "Image Generation 토글이 저장되지 않음", "True", "False")

    assert edit_page.is_code_execution_toggle_selected(), \
        format_error(tcid, "Code Execution 토글이 저장되지 않음", "True", "False")


def _create_agent_with_all_features(driver, agent_name):
    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    agent_builder_page = my_agent_page.click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    agent_builder_page.enter_name(agent_name)
    agent_builder_page.enter_rules("Test Rules")

    agent_builder_page.click_web_search_toggle()
    agent_builder_page.click_web_browsing_toggle()
    agent_builder_page.click_image_generation_toggle()
    agent_builder_page.click_code_execution_toggle()

    agent_builder_page.trigger_blur()
    time.sleep(1)

    agent_builder_page.wait_for_create_button_to_be_enabled()
    agent_builder_page.click_create_button()
    agent_builder_page.wait_for_modal_to_disappear()
    agent_builder_page.click_modal_save_button()

    time.sleep(1)
    my_agent_page.load()


def test_my_agent_018_feature_web_search(driver):
    tcid = TCID(18)
    agent_name = f"TC-018 Web Search {int(time.time())}"

    login(driver)
    time.sleep(0.5)
    _create_agent_with_all_features(driver, agent_name)

    my_agent_page = MyAgentPage(driver)
    chat_page = my_agent_page.click_agent_by_title(agent_name)

    initial_count = chat_page.get_initial_response_count()
    chat_page.send_message("오늘 인천 날씨 어때?")

    assert chat_page.wait_for_status_message(chat_page.STATUS_WEB_SEARCH), \
        format_error(tcid, "웹 검색 질문 후, '검색 중...' 상태 메시지가 표시되지 않음",
                     "'검색 및 결과 생성 중...' 메시지 표시", "표시되지 않음")

    assert chat_page.wait_for_final_response(initial_count), \
        format_error(tcid, "웹 검색 질문 후, 최종 응답을 받지 못함",
                     "최종 응답 표시", "응답 없음 (타임아웃)")


def test_my_agent_019_feature_web_browsing(driver):
    tcid = TCID(19)
    agent_name = f"TC-019 Web Browsing {int(time.time())}"

    login(driver)
    time.sleep(0.5)
    _create_agent_with_all_features(driver, agent_name)

    my_agent_page = MyAgentPage(driver)
    chat_page = my_agent_page.click_agent_by_title(agent_name)

    initial_count = chat_page.get_initial_response_count()
    chat_page.send_message("https://elice.io/ko 여기 들어가봐")

    assert chat_page.wait_for_status_message(chat_page.STATUS_WEB_BROWSING), \
        format_error(tcid, "웹 브라우징 질문 후, '탐색 중...' 상태 메시지가 표시되지 않음",
                     "'내용을 탐색하고 분석하는 중...' 메시지 표시", "표시되지 않음")

    assert chat_page.wait_for_final_response(initial_count), \
        format_error(tcid, "웹 브라우징 질문 후, 최종 응답을 받지 못함",
                     "최종 응답 표시", "응답 없음 (타임아웃)")


def test_my_agent_020_feature_code_execution(driver):
    tcid = TCID(20)
    agent_name = f"TC-020 Code Exec {int(time.time())}"

    login(driver)
    time.sleep(0.5)
    _create_agent_with_all_features(driver, agent_name)

    my_agent_page = MyAgentPage(driver)
    chat_page = my_agent_page.click_agent_by_title(agent_name)

    initial_count = chat_page.get_initial_response_count()
    chat_page.send_message("파이썬으로 1부터 10까지 더해봐")

    assert chat_page.wait_for_status_message(chat_page.STATUS_CODE_EXECUTION), \
        format_error(tcid, "코드 실행 질문 후, '코드 실행 중...' 상태 메시지가 표시되지 않음",
                     "'코드 실행 중:' 메시지 표시", "표시되지 않음")

    assert chat_page.wait_for_final_response(initial_count), \
        format_error(tcid, "코드 실행 질문 후, 최종 응답을 받지 못함",
                     "최종 응답 표시", "응답 없음 (타임아웃)")


def test_my_agent_021_feature_image_generation(driver):
    tcid = TCID(21)
    agent_name = f"TC-021 Image Gen {int(time.time())}"

    login(driver)
    time.sleep(0.5)
    _create_agent_with_all_features(driver, agent_name)

    my_agent_page = MyAgentPage(driver)
    chat_page = my_agent_page.click_agent_by_title(agent_name)

    initial_count = chat_page.get_initial_response_count()
    chat_page.send_message("개구리 그려봐")

    assert chat_page.wait_for_status_message(chat_page.STATUS_IMAGE_GENERATION), \
        format_error(tcid, "이미지 생성 질문 후, '이미지 생성 중...' 상태 메시지가 표시되지 않음",
                     "'프롬프트로부터 이미지 생성 중:' 메시지 표시", "표시되지 않음")

    assert chat_page.wait_for_final_response(initial_count), \
        format_error(tcid, "이미지 생성 질문 후, 최종 응답을 받지 못함",
                     "최종 응답 표시", "응답 없음 (타임아웃)")

def _get_asset_path(file_name):
    project_root = os.path.dirname(os.path.dirname(__file__))
    print(project_root)
    return os.path.abspath(os.path.join(project_root, f"src/resources/assets/{file_name}"))

def test_my_agent_022_profile_image_upload(driver):
    tcid = TCID(22)
    login(driver)
    time.sleep(0.5)


    agent_builder_page = MyAgentPage(driver).click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    file_path = _get_asset_path("frog.png")
    assert os.path.exists(file_path), \
        format_error(tcid, "테스트 파일 없음", "frog.png 파일이 존재해야 함", "파일을 찾을 수 없음")

    agent_builder_page.upload_profile_image(file_path)

    assert agent_builder_page.is_profile_image_uploaded(), \
        format_error(tcid, "프로필 이미지 업로드 실패",
                     "img 태그가 src 속성과 함께 표시됨", "표시되지 않음")


def test_my_agent_023_knowledge_file_upload(driver):
    tcid = TCID(23)
    file_name = "frog.png"

    login(driver)
    time.sleep(0.5)

    agent_builder_page = MyAgentPage(driver).click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    file_path = _get_asset_path("frog.png")
    assert os.path.exists(file_path), \
        format_error(tcid, "테스트 파일 없음", f"{file_name} 파일이 존재해야 함", "파일을 찾을 수 없음")

    agent_builder_page.upload_knowledge_file(file_path)

    assert agent_builder_page.is_knowledge_file_uploaded(file_name), \
        format_error(tcid, "지식 파일 업로드 실패",
                     f"'{file_name}' 및 '성공' 상태가 표시됨", "표시되지 않음")