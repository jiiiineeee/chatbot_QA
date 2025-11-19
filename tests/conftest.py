import pytest
import allure
import os
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.chrome.service import Service as ChromeService
from src.pages.my_agent_page import MyAgentPage
from src.utils.helpers import login


@pytest.fixture(scope="session")
def driver():
    run_env = os.getenv("RUN_ENV", "local")  # local / jenkins

    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    # options.add_argument("--headless=new")
    if run_env == "docker":
        options.binary_location = "/usr/bin/chromium"
    if run_env == "jenkins" or run_env == "docker":
        # Jenkins 컨테이너용 설정
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--start-maximized")
        options.add_argument("--no-sandbox")
        options.add_argument("--lang=ko_KR")
        options.add_argument("--font-render-hinting=none")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")

        service = ChromeService(executable_path="/usr/bin/chromedriver")
        driver = webdriver.Chrome(service=service, options=options)
    else:
        # 로컬용 설정
        driver = webdriver.Chrome(options=options)

    driver.implicitly_wait(5)
    login(driver)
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
    agent_builder_page.wait_for_create_button_to_be_enabled()
    agent_builder_page.click_create_button()

    assert agent_builder_page.is_public_settings_modal_displayed(), "Public settings modal did not appear."
    agent_builder_page.click_modal_save_button()
    assert agent_builder_page.wait_for_modal_to_disappear(), "Public settings modal did not disappear after save."

    my_agent_page.load()
    try:
        my_agent_page._find_agent_card_link_by_title(agent_name)
    except TimeoutException:
        pytest.fail(f"에이전트 '{agent_name}'가 생성된 후 목록에 나타나지 않았습니다.")


@pytest.fixture
def agent_factory(driver):
    created_agents = []
    wait = WebDriverWait(driver, 10)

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
            card_to_delete = my_agent_page._find_agent_card_link_by_title(agent_name)
            my_agent_page.click_delete_agent_by_title(agent_name)

            assert my_agent_page.is_delete_modal_displayed(), f"Delete modal for {agent_name} did not appear."
            my_agent_page.click_delete_modal_delete_button()
            assert my_agent_page.wait_for_delete_modal_to_disappear(), f"Delete modal for {agent_name} did not disappear."
            
            wait.until(EC.staleness_of(card_to_delete))
        except Exception as e:
            print(f"Could not clean up agent '{agent_name}'. It might have been deleted during the test. Error: {e}")
            pass
