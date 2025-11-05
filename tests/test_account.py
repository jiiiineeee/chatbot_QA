import time

from src.pages.account_page import Accountpage
from src.utils.helpers import login


def login_and_load(driver):
    login(driver)
    time.sleep(5)

    account_page = Accountpage(driver)
    account_page.load()

    # all_agents = account_page.get_all_agent_cards()

    # assert len(all_agents) > 0, "페이지에서 에이전트 카드를 하나도 찾지 못했습니다."

    # print(f"\n총 {len(all_agents)}개의 AI 에이전트 카드를 찾았습니다.")

    # for agent_element in all_agents:
    #     details = agent_page.get_agent_card_details(agent_element)
    #     print(f"제목: {details['title']}, 작성자: {details['author']}")
    #     assert details['title'] != ""
