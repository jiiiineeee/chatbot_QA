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
