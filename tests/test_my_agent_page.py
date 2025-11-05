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


def test_my_agent_014_add_single_starter(driver):
    tcid = TCID(14)
    login(driver)
    time.sleep(0.5)

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    agent_builder_page = my_agent_page.click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    # 1. (절차 1) 'Hello' 입력
    agent_builder_page.enter_conversation_starter(0, "Hello")
    agent_builder_page.trigger_blur()  # 새 입력창 생성을 위한 onBlur

    # 2. (기대결과 2) 새 입력창(index 1)이 생성되었는지 확인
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