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