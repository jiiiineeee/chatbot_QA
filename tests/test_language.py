import time
import pytest
import os
import json

from src.pages.agent_builder_page import AgentBuilderPage
from src.pages.agent_page import AgentPage
from src.pages.my_agent_page import MyAgentPage
from src.utils.helpers import login, format_error, LanguageSwitcher
from tests.test_my_agent_page import _create_agent_with_all_features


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
        (4, "en"),
        (5, "ja"),
        (6, "th"),
    ]
)
def test_lang_004_005_006_profile_modal_ui(driver, tcid_num, lang_code):
    tcid = TCID(tcid_num)

    login(driver)
    time.sleep(0.5)

    switcher = LanguageSwitcher(driver)
    switcher.change_language(lang_code)

    lang_pack = _get_lang_pack(lang_code)
    time.sleep(0.5)
    switcher.open_profile_modal()

    assert switcher.get_account_management_text() == lang_pack["profile_account"], \
        format_error(tcid, "프로필 모달 '계정 관리' 불일치", lang_pack["profile_account"], switcher.get_account_management_text())

    assert switcher.get_payment_history_text() == lang_pack["profile_payment"], \
        format_error(tcid, "프로필 모달 '결제 내역' 불일치", lang_pack["profile_payment"], switcher.get_payment_history_text())

    assert switcher.get_language_settings_text() == lang_pack["profile_language"], \
        format_error(tcid, "프로필 모달 '언어 설정' 불일치", lang_pack["profile_language"], switcher.get_language_settings_text())

    assert switcher.get_extra_text() == lang_pack["profile_extra"], \
        format_error(tcid, "프로필 모달 '기타' 불일치", lang_pack["profile_extra"], switcher.get_extra_text())

    assert switcher.get_customer_center_text() == lang_pack["profile_support"], \
        format_error(tcid, "프로필 모달 '고객센터' 불일치", lang_pack["profile_support"], switcher.get_customer_center_text())

    assert switcher.get_logout_text() == lang_pack["profile_logout"], \
        format_error(tcid, "프로필 모달 '로그아웃' 불일치", lang_pack["profile_logout"], switcher.get_logout_text())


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


@pytest.mark.parametrize(
    "tcid_num, lang_code",
    [
        (19, "en"),
        (20, "ja"),
        (21, "th"),
    ],
)
def test_lang_019_020_021_agent_builder_ui(driver, tcid_num, lang_code):
    tcid = TCID(tcid_num)

    login(driver)
    time.sleep(0.5)

    switcher = LanguageSwitcher(driver)
    switcher.change_language(lang_code)
    lang_pack = _get_lang_pack(lang_code)

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    agent_builder_page = my_agent_page.click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    assert agent_builder_page.get_chat_tab_text() == lang_pack["builder_chat_tab"], \
        format_error(tcid, "Chat 탭 텍스트 불일치", lang_pack["builder_chat_tab"], agent_builder_page.get_chat_tab_text())

    assert agent_builder_page.get_settings_tab_text() == lang_pack["builder_settings_tab"], \
        format_error(tcid, "Settings 탭 텍스트 불일치", lang_pack["builder_settings_tab"],
                     agent_builder_page.get_settings_tab_text())

    assert agent_builder_page.get_name_label_text() == lang_pack["builder_name_label"], \
        format_error(tcid, "Name 레이블 텍스트 불일치", lang_pack["builder_name_label"],
                     agent_builder_page.get_name_label_text())

    assert agent_builder_page.get_description_label_text() == lang_pack["builder_desc_label"], \
        format_error(tcid, "Description 레이블 텍스트 불일치", lang_pack["builder_desc_label"],
                     agent_builder_page.get_description_label_text())

    assert agent_builder_page.get_rules_label_text() == lang_pack["builder_rules_label"], \
        format_error(tcid, "Rules 레이블 텍스트 불일치", lang_pack["builder_rules_label"],
                     agent_builder_page.get_rules_label_text())

    assert agent_builder_page.get_starter_label_text() == lang_pack["builder_starter_label"], \
        format_error(tcid, "Starter 레이블 텍스트 불일치", lang_pack["builder_starter_label"],
                     agent_builder_page.get_starter_label_text())

    assert agent_builder_page.get_name_placeholder_text() == lang_pack["builder_name_placeholder"], \
        format_error(tcid, "Name 플레이스홀더 텍스트 불일치", lang_pack["builder_name_placeholder"],
                     agent_builder_page.get_name_placeholder_text())

    assert agent_builder_page.get_description_placeholder_text() == lang_pack["builder_desc_placeholder"], \
        format_error(tcid, "Description 플레이스홀더 텍스트 불일치", lang_pack["builder_desc_placeholder"],
                     agent_builder_page.get_description_placeholder_text())

    assert agent_builder_page.get_rules_placeholder_text() == lang_pack["builder_rules_placeholder"], \
        format_error(tcid, "Rules 플레이스홀더 텍스트 불일치", lang_pack["builder_rules_placeholder"],
                     agent_builder_page.get_rules_placeholder_text())

    assert agent_builder_page.get_starter_placeholder_text() == lang_pack["builder_starter_placeholder"], \
        format_error(tcid, "Starter 플레이스홀더 텍스트 불일치", lang_pack["builder_starter_placeholder"],
                     agent_builder_page.get_starter_placeholder_text())

    assert agent_builder_page.get_features_title_text() == lang_pack["builder_features_title"], \
        format_error(tcid, "Features 타이틀 텍스트 불일치", lang_pack["builder_features_title"],
                     agent_builder_page.get_features_title_text())


@pytest.mark.parametrize(
    "tcid_num, lang_code",
    [
        (16, "en"),
        (17, "ja"),
        (18, "th"),
    ]
)
def test_lang_016_017_018_delete_modal_ui(driver, tcid_num, lang_code):
    tcid = TCID(tcid_num)
    agent_name = f"TC-016-018 Delete Test {int(time.time())}"

    login(driver)
    time.sleep(0.5)
    switcher = LanguageSwitcher(driver)
    time.sleep(0.5)
    switcher.change_language(lang_code)
    time.sleep(0.5)
    _create_agent_with_all_features(driver, agent_name)

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    my_agent_page.click_delete_agent_by_title(agent_name)



    lang_pack = _get_lang_pack(lang_code)



    title_text = my_agent_page.get_delete_modal_title_text()
    assert title_text == lang_pack["delete_modal_title"], \
        format_error(tcid, f"삭제 모달 제목({lang_code}) 불일치",
                     lang_pack["delete_modal_title"], title_text)

    body_text = my_agent_page.get_delete_modal_body_text()
    assert body_text == lang_pack["delete_modal_body"], \
        format_error(tcid, f"삭제 모달 본문({lang_code}) 불일치",
                     lang_pack["delete_modal_body"], body_text)

    cancel_text = my_agent_page.get_delete_modal_cancel_text()
    assert cancel_text == lang_pack["delete_modal_cancel"], \
        format_error(tcid, f"삭제 모달 취소버튼({lang_code}) 불일치",
                     lang_pack["delete_modal_cancel"], cancel_text)

    delete_text = my_agent_page.get_delete_modal_delete_text()
    assert delete_text == lang_pack["delete_modal_delete"], \
        format_error(tcid, f"삭제 모달 삭제버튼({lang_code}) 불일치",
                     lang_pack["delete_modal_delete"], delete_text)


@pytest.mark.parametrize(
    "tcid_num, lang_code",
    [
        (22, "en"),
        (23, "ja"),
        (24, "th"),
    ]
)
def test_lang_022_023_024_agent_builder_tools_ui(driver, tcid_num, lang_code):
    tcid = TCID(tcid_num)

    login(driver)
    time.sleep(0.5)
    switcher = LanguageSwitcher(driver)
    switcher.change_language(lang_code)
    time.sleep(0.5)

    lang_pack = _get_lang_pack(lang_code)

    my_agent_page = MyAgentPage(driver)
    agent_builder_page = my_agent_page.click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    time.sleep(0.5)

    expected_web_search = lang_pack["builder_tool_web_search"]
    expected_web_browsing = lang_pack["builder_tool_web_browsing"]
    expected_image_gen = lang_pack["builder_tool_image_generation"]
    expected_code_exec = lang_pack["builder_tool_code_execution"]

    web_search_text = agent_builder_page.get_web_search_label_text()
    assert web_search_text == expected_web_search, \
        format_error(tcid, f"Web Search 레이블({lang_code}) 불일치",
                     expected_web_search, web_search_text)

    web_browsing_text = agent_builder_page.get_web_browsing_label_text()
    assert web_browsing_text == expected_web_browsing, \
        format_error(tcid, f"Web Browsing 레이블({lang_code}) 불일치",
                     expected_web_browsing, web_browsing_text)

    image_gen_text = agent_builder_page.get_image_generation_label_text()
    assert image_gen_text == expected_image_gen, \
        format_error(tcid, f"Image Generation 레이블({lang_code}) 불일치",
                     expected_image_gen, image_gen_text)

    code_exec_text = agent_builder_page.get_code_execution_label_text()
    assert code_exec_text == expected_code_exec, \
        format_error(tcid, f"Code Execution 레이블({lang_code}) 불일치",
                     expected_code_exec, code_exec_text)


@pytest.mark.parametrize(
    "tcid_num, lang_code",
    [
        (25, "en"),
        (26, "ja"),
        (27, "th"),
    ],
)
def test_lang_025_026_027_agent_builder_chat_ui(driver, tcid_num, lang_code):
    tcid = TCID(tcid_num)

    login(driver)
    time.sleep(0.5)

    switcher = LanguageSwitcher(driver)
    switcher.change_language(lang_code)

    lang_pack = _get_lang_pack(lang_code)

    my_agent_page = MyAgentPage(driver)
    agent_builder_page = my_agent_page.click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    agent_builder_page.click_chat_tab()

    welcome_text = agent_builder_page.get_chat_welcome_message()
    expected_welcome = lang_pack["builder_chat_welcome_1"]
    assert welcome_text == expected_welcome, \
        format_error(tcid, f"'Chat' 탭 환영 메시지({lang_code}) 불일치",
                     expected_welcome, welcome_text)

    placeholder = agent_builder_page.get_chat_placeholder_text()
    expected_placeholder = lang_pack["builder_chat_placeholder"]
    assert placeholder == expected_placeholder, \
        format_error(tcid, f"'Chat' 탭 플레이스홀더({lang_code}) 불일치",
                     expected_placeholder, placeholder)


@pytest.mark.parametrize(
    "tcid_num, lang_code",
    [
        (28, "en"),
        (29, "ja"),
        (30, "th"),
    ],
)
def test_lang_028_029_030_agent_builder_preview_ui(driver, tcid_num, lang_code):
    tcid = TCID(tcid_num)

    login(driver)
    time.sleep(0.5)

    switcher = LanguageSwitcher(driver)
    switcher.change_language(lang_code)

    lang_pack = _get_lang_pack(lang_code)

    my_agent_page = MyAgentPage(driver)
    agent_builder_page = my_agent_page.click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    title_text = agent_builder_page.get_preview_title_text()
    expected_title = lang_pack["builder_preview_title"]
    assert title_text == expected_title, \
        format_error(tcid, f"'Preview' 타이틀({lang_code}) 불일치",
                     expected_title, title_text)

    placeholder = agent_builder_page.get_preview_placeholder_text()
    expected_placeholder = lang_pack["builder_preview_placeholder"]
    assert placeholder == expected_placeholder, \
        format_error(tcid, f"'Preview' 플레이스홀더({lang_code}) 불일치",
                     expected_placeholder, placeholder)