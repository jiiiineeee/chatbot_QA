import time
import pytest  # pytest를 사용한다고 가정
from src.pages.agent_page import AgentPage
from src.utils.helpers import login


def test_check_default_agents(driver):
    """
    시나리오: 'Agent Explorer' 페이지 진입 시 기본 제공되는 3종의
    에이전트(네이티브, 생기부, 엘리스)가 정상적으로 표시되는지 확인한다.
    """
    login(driver)
    time.sleep(0.5)

    agent_page = AgentPage(driver)
    agent_page.load()

    all_data = agent_page.get_all_agent_card_data()

    assert len(all_data) >= 3, \
        f"페이지에서 3개 미만의 에이전트만 찾았습니다. (총 {len(all_data)}개)"

    all_titles = [item['title'] for item in all_data]

    found_native = any("네이티브 영어 번역 코치" in title for title in all_titles)
    found_saengibu = any("생기부 작성 AI 도우미" in title for title in all_titles)
    found_elice = any("엘리스 온보딩 챗봇" in title for title in all_titles)


    assert found_native, "시나리오 실패: '네이티브 영어 번역 코치' 키워드를 포함하는 기본 에이전트를 찾을 수 없습니다."
    assert found_saengibu, "시나리오 실패: '생기부 작성 AI 도우미' 키워드를 포함하는 기본 에이전트를 찾을 수 없습니다."
    assert found_elice, "시나리오 실패: '엘리스 온보딩 챗봇' 키워드를 포함하는 기본 에이전트를 찾을 수 없습니다."
