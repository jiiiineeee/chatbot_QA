import time
import pytest
from src.pages.my_agent_page import MyAgentPage
from src.pages.agent_builder_page import AgentBuilderPage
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


def test_my_agent_003_navigate_to_create_page(driver):
    login(driver)
    time.sleep(0.5)

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    agent_builder_page = my_agent_page.click_create_agent_button()

    assert agent_builder_page.is_draft_badge_displayed(), \
        "기대결과(2): 'Draft' 배지가 표시되지 않았습니다."

    assert agent_builder_page.is_chat_tab_displayed(), \
        "기대결과(3): 'Create with chat' 탭이 표시되지 않았습니다."

    assert agent_builder_page.is_settings_tab_displayed(), \
        "기대결과(3): 'Settings' 탭이 표시되지 않았습니다."

    assert agent_builder_page.is_settings_tab_selected(), \
        "기대결과(4): 'Settings' 탭이 기본으로 활성화되어 있지 않습니다."


def test_my_agent_004_settings_tab_ui_verification(driver):
    login(driver)
    time.sleep(0.5)

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    agent_builder_page = my_agent_page.click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    assert agent_builder_page.is_image_button_displayed(), \
        "기대결과(1a): '이미지 버튼'이 표시되지 않았습니다."

    assert agent_builder_page.is_name_input_displayed(), \
        "기대결과(1b): 'Name' 입력 필드가 표시되지 않았습니다."

    assert agent_builder_page.is_description_input_displayed(), \
        "기대결과(1c): 'Description' 입력 필드가 표시되지 않았습니다."

    assert agent_builder_page.is_rules_textarea_displayed(), \
        "기대결과(1d): 'Rules' 입력 필드가 표시되지 않았습니다."

    assert agent_builder_page.is_starter_input_displayed(), \
        "기대결과(1e): 'Starting conversation' 입력 필드가 표시되지 않았습니다."

    assert agent_builder_page.is_knowledge_upload_displayed(), \
        "기대결과(2): 'Knowledge' 섹션의 'File upload' 버튼이 표시되지 않았습니다."

    assert agent_builder_page.is_features_fieldset_displayed(), \
        "TC-MYAGENT-005: 'Features' 섹션이 표시되지 않았습니다."


def test_my_agent_005_features_toggle(driver):
    login(driver)
    time.sleep(0.5)

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    agent_builder_page = my_agent_page.click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    assert agent_builder_page.is_features_fieldset_displayed(), \
        "기대결과(1, 2): 'Features' 섹션이 표시되지 않았습니다."

    agent_builder_page.click_web_search_toggle()

    time.sleep(0.1)

    assert agent_builder_page.is_web_search_toggle_selected(), \
        "기대결과(3): 'Web search' 토글이 클릭 후에도 선택(checked) 상태가 아닙니다."