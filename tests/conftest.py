import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
import time
from src.pages.my_agent_page import MyAgentPage


# 로컬용 driver

# @pytest.fixture
# def driver():
#     options = webdriver.ChromeOptions()
#     options.add_argument("--window-size=1920,1080")
#     # options.add_argument("--headless")
#     driver = webdriver.Chrome(options=options)
#     driver.implicitly_wait(5)
#     yield driver
#     driver.quit()

# jenkins driver

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    # Jenkins 컨테이너용 headless & 안정 플래그
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    
    # 🔽 추가 (chromium, chromedriver 직접 지정)
    service = ChromeService(executable_path="/usr/bin/chromedriver")
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()
    
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # setup / call / teardown 어느 단계에서든 실패하면 스크린샷 첨부
    outcome = yield
    result = outcome.get_result()

    # 실패한 단계에서 driver 가져오기
    if result.failed:
        driver = item.funcargs.get("driver", None)

        if driver:
            # 스크린샷 첨부
            allure.attach(
                driver.get_screenshot_as_png(),
                name=f"screenshot_{result.when}",
                attachment_type=allure.attachment_type.PNG
            )

def _create_agent(driver, agent_name, with_all_features=True):
    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()

    agent_builder_page = my_agent_page.click_create_agent_button()
    agent_builder_page.wait_for_form_to_load()

    agent_builder_page.enter_name(agent_name)
    agent_builder_page.enter_rules("Test Rules")

    if with_all_features:
        agent_builder_page.click_web_search_toggle()
        agent_builder_page.click_web_browsing_toggle()
        agent_builder_page.click_image_generation_toggle()
        agent_builder_page.click_code_execution_toggle()

    agent_builder_page.trigger_blur()
    time.sleep(1)

    agent_builder_page.wait_for_create_button_to_be_enabled()
    agent_builder_page.click_create_button()

    assert agent_builder_page.is_public_settings_modal_displayed(), "Public settings modal did not appear."
    agent_builder_page.click_modal_save_button()
    assert agent_builder_page.wait_for_modal_to_disappear(), "Public settings modal did not disappear after save."

    my_agent_page.load()
    time.sleep(1)

@pytest.fixture
def agent_factory(driver):
    created_agents = []

    def _factory(agent_name, with_all_features=True):
        _create_agent(driver, agent_name, with_all_features)
        created_agents.append(agent_name)
        return agent_name

    yield _factory

    if not created_agents:
        return

    my_agent_page = MyAgentPage(driver)
    my_agent_page.load()
    for agent_name in created_agents:
        try:
            my_agent_page.click_delete_agent_by_title(agent_name)
            assert my_agent_page.is_delete_modal_displayed(), f"Delete modal for {agent_name} did not appear."
            my_agent_page.click_delete_modal_delete_button()
            assert my_agent_page.wait_for_delete_modal_to_disappear(), f"Delete modal for {agent_name} did not disappear."
            time.sleep(1)
        except Exception:
            print(f"Could not clean up agent '{agent_name}'. It might have been deleted during the test.")
            pass
