import time

from src.pages.agent_page import AgentPage
from src.utils.helpers import login


def test_load_and_list_agents(driver):
    login(driver)
    time.sleep(0.5)

    agent_page = AgentPage(driver)
    agent_page.load()

    all_agents = agent_page.get_all_agent_cards()

    assert len(all_agents) > 0, "페이지에서 에이전트 카드를 하나도 찾지 못했습니다."

    print(f"\n총 {len(all_agents)}개의 AI 에이전트 카드를 찾았습니다.")

    for agent_element in all_agents:
        details = agent_page.get_agent_card_details(agent_element)
        print(f"제목: {details['title']}, 작성자: {details['author']}")
        assert details['title'] != ""
