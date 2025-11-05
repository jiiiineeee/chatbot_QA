import time
import pytest
from src.pages.my_agent_page import MyAgentPage
from src.utils.helpers import login


def test_my_agent_001_ui_verification(driver):
    login(driver)
    time.sleep(0.5)

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    assert my_agent_page.is_header_displayed(), \
        "기대결과(1): 페이지 헤더('내 에이전트')가 표시되지 않았습니다."

    assert my_agent_page.is_create_button_displayed(), \
        "기대결과(3): '+ 만들기' 버튼이 표시되지 않았습니다."

    assert my_agent_page.is_agent_list_container_present(), \
        "기대결과(2): 에이전트 리스트 컨테이너('virtuoso-item-list')가 DOM에 존재하지 않습니다."