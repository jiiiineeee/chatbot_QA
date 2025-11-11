import time
import pytest
import os
import json
from src.pages.agent_page import AgentPage
from src.pages.my_agent_page import MyAgentPage
from src.utils.helpers import login, format_error, LanguageSwitcher


def TCID(num):
    return f"TC-LANG-{str(num).zfill(3)}"


def _get_lang_pack(lang_code):
    base_dir = os.path.dirname(os.path.dirname(__file__))
    file_path = os.path.join(base_dir, f"src/resources/i18n/{lang_code}.json")
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            data["lang_code"] = lang_code
            return data
    except FileNotFoundError:
        pytest.fail(f"언어 리소스 파일을 찾을 수 없습니다: {file_path}")


@pytest.mark.parametrize(
    "tcid_num, lang_code",
    [
        (10, "en"),
        (11, "ja"),
        (12, "th"),
    ]
)
def test_lang_010_011_012_agent_explorer_ui(driver, tcid_num, lang_code):
    tcid = TCID(tcid_num)

    login(driver)
    time.sleep(0.5)

    switcher = LanguageSwitcher(driver)
    switcher.change_language(lang_code)

    lang_pack = _get_lang_pack(lang_code)

    agent_page = AgentPage(driver)
    agent_page.load()

    time.sleep(0.5)
    title_text = agent_page.get_page_title().replace("\n", " ")
    expected_title = lang_pack["page_title"].replace("\n", " ")
    assert title_text == expected_title, \
        format_error(tcid, f"페이지 타이틀({lang_code}) 불일치",
                     expected_title, title_text)

    header_text = agent_page.get_page_header()
    expected_header = lang_pack["tab_header"]
    assert header_text == expected_header, \
        format_error(tcid, f"탭 헤더({lang_code}) 불일치",
                     expected_header, header_text)

    my_agents_text = agent_page.get_my_agents_tab_text()
    expected_my_agents = lang_pack["my_agents_tab"]
    assert my_agents_text == expected_my_agents, \
        format_error(tcid, f"'My Agents' 탭({lang_code}) 불일치",
                     expected_my_agents, my_agents_text)

    create_text = agent_page.get_create_tab_text()
    expected_create = lang_pack["create_tab"]
    assert create_text == expected_create, \
        format_error(tcid, f"'Create' 탭({lang_code}) 불일치",
                     expected_create, create_text)

    placeholder = agent_page.get_search_placeholder_text()
    expected_placeholder = lang_pack["search_placeholder"]
    assert placeholder == expected_placeholder, \
        format_error(tcid, f"검색창 플레이스홀더({lang_code}) 불일치",
                     expected_placeholder, placeholder)


@pytest.mark.parametrize(
    "tcid_num, lang_code",
    [
        (13, "en"),
        (14, "ja"),
        (15, "th"),
    ]
)
def test_lang_013_014_015_my_agent_ui(driver, tcid_num, lang_code):
    tcid = TCID(tcid_num)

    login(driver)
    time.sleep(0.5)

    switcher = LanguageSwitcher(driver)
    switcher.change_language(lang_code)

    lang_pack = _get_lang_pack(lang_code)

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    header_text = my_agent_page.get_header_text()
    expected_header = lang_pack["my_agents_title"]
    assert header_text == expected_header, \
        format_error(tcid, f"페이지 타이틀({lang_code}) 불일치",
                     expected_header, header_text)

    button_text = my_agent_page.get_create_button_text()
    expected_button = lang_pack["create_button"]
    assert button_text == expected_button, \
        format_error(tcid, f"생성 버튼 텍스트({lang_code}) 불일치",
                     expected_button, button_text)