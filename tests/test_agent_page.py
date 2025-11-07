import time
import pytest
from src.pages.agent_page import AgentPage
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


def test_agent_002_update_button_disabled(driver):
    tcid = TCID(2)
    agent_name = "네이티브 영어 번역 코치"

    login(driver)
    time.sleep(0.5)

    agent_page = AgentPage(driver)
    agent_page.load()

    edit_page = agent_page.click_edit_agent_by_title(agent_name)
    edit_page.wait_for_form_to_load()

    time.sleep(1.0)

    assert edit_page.is_update_button_disabled(), \
        format_error(tcid, "수정 페이지 진입 시 'Update' 버튼이 활성화되어 있음",
                     "'Update' 버튼이 비활성화(disabled) 상태", "활성화 상태")


def test_agent_004_search_agent(driver):
    tcid = TCID(4)
    search_term = "엘리스 온보딩 챗봇"

    login(driver)
    time.sleep(0.5)

    agent_page = AgentPage(driver)
    agent_page.load()

    agent_page.search_agent(search_term)

    all_data = agent_page.get_all_agent_card_data()
    all_titles = [item['title'] for item in all_data]

    assert len(all_titles) > 0, \
        format_error(tcid, f"'{search_term}' 검색 결과가 없음",
                     "1개 이상의 결과", "0개")

    found = any(search_term in title for title in all_titles)
    assert found, \
        format_error(tcid, f"'{search_term}' 검색 결과 불일치",
                     f"'{search_term}'을(를) 포함하는 결과", f"결과: {all_titles}")


def test_agent_005_chat_room_ui(driver):
    tcid = TCID(5)
    agent_name = "네이티브 영어 번역 코치"

    login(driver)
    time.sleep(0.5)

    agent_page = AgentPage(driver)
    agent_page.load()

    chat_page = agent_page.click_agent_by_title(agent_name)

    assert chat_page.is_agent_name_displayed(agent_name), \
        format_error(tcid, "채팅방 상단에 에이전트 이름이 표시되지 않음",
                     f"'{agent_name}' 표시", "표시되지 않음 또는 이름 불일치")

    assert chat_page.is_chat_input_displayed(), \
        format_error(tcid, "채팅방에 메시지 입력창이 표시되지 않음",
                     "입력창 표시됨", "표시되지 않음")

    assert chat_page.is_submit_button_displayed(), \
        format_error(tcid, "채팅방에 전송 버튼이 표시되지 않음",
                     "전송 버튼 표시됨", "표시되지 않음")

    assert chat_page.is_starting_conversation_displayed(), \
        format_error(tcid, "채팅방에 'Starting Conversation' 예시가 표시되지 않음",
                     "시작 대화 예시 표시됨", "표시되지 않음")

def test_agent_010_delete_default_agent_fails(driver):
    tcid = TCID(4)
    agent_name_to_delete = "네이티브 영어 번역 코치"
    expected_error_message = "에이전트 삭제 도중 문제가 발생하였습니다."

    login(driver)
    time.sleep(0.5)

    agent_page = AgentPage(driver)
    agent_page.load()

    agent_page.click_delete_agent_by_title(agent_name_to_delete)

    assert agent_page.is_error_snackbar_visible(), \
        format_error(tcid,
                     "기본 에이전트 삭제 시 에러 스낵바가 표시되지 않음",
                     "에러 스낵바가 화면에 표시되어야 함",
                     "에러 스낵바가 표시되지 않음")

    actual_error_message = agent_page.get_error_snackbar_text()
    assert expected_error_message in actual_error_message, \
        format_error(tcid,
                     "에러 스낵바의 텍스트가 올바르지 않음",
                     f"'{expected_error_message}'",
                     f"'{actual_error_message}'")