import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

from src.pages.agent_builder_page import AgentBuilderPage


class MyAgentPage:
    URL = "https://qatrack.elice.io/ai-helpy-chat/agent/mine"

    PAGE_HEADER = (By.XPATH, "//h6[text()='내 에이전트']")
    CREATE_AGENT_BUTTON = (By.CSS_SELECTOR, "a[href='/ai-helpy-chat/agent/builder']")

    AGENT_LIST_CONTAINER = (By.CSS_SELECTOR, "div[data-testid='virtuoso-item-list']")
    AGENT_CARD_WRAPPERS = (By.CSS_SELECTOR, "div.MuiGrid-item[data-index]")

    CARD_ROOT_LINK = (By.CSS_SELECTOR, "a.MuiCard-root")
    CARD_TITLE = (By.CSS_SELECTOR, "p.MuiTypography-noWrap")
    CARD_DESCRIPTION = (By.CSS_SELECTOR, "p.MuiTypography-body2")
    CARD_VISIBILITY_OR_STATUS = (By.CSS_SELECTOR, "span.MuiTypography-caption")
    CARD_EDIT_BUTTON = (By.CSS_SELECTOR, "button[data-testid='penIcon']")
    CARD_DELETE_BUTTON = (By.CSS_SELECTOR, "button[data-testid='trashIcon']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def load(self):
        self.driver.get(self.URL)
        try:
            self.wait.until(EC.presence_of_element_located(self.PAGE_HEADER))
        except TimeoutException:
            raise Exception("MyAgentPage를 로드하지 못했거나, 페이지 헤더를 찾지 못했습니다.")

    def is_header_displayed(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.PAGE_HEADER)).is_displayed()
        except TimeoutException:
            return False

    def is_create_button_displayed(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.CREATE_AGENT_BUTTON)).is_displayed()
        except TimeoutException:
            return False

    def is_agent_list_container_present(self):
        try:
            self.wait.until(EC.presence_of_element_located(self.AGENT_LIST_CONTAINER))
            return True
        except TimeoutException:
            return False

    def click_create_agent_button(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CREATE_AGENT_BUTTON)
        ).click()

        return AgentBuilderPage(self.driver)

