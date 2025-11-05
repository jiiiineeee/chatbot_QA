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

    def get_all_my_agent_card_data(self):
        collected_indices = set()
        all_card_data = []
        retries = 3

        while retries > 0:
            last_count = len(collected_indices)
            current_wrappers = self.driver.find_elements(*self.AGENT_CARD_WRAPPERS)

            if not current_wrappers:
                break

            for wrapper in current_wrappers:
                try:
                    index_str = wrapper.get_attribute("data-index")
                    if not index_str or index_str in collected_indices:
                        continue
                    collected_indices.add(index_str)
                    details = self.get_my_agent_card_details(wrapper)
                    details['data-index'] = index_str
                    all_card_data.append(details)
                except NoSuchElementException:
                    pass

            last_element_in_dom = current_wrappers[-1]
            self.driver.execute_script("arguments[0].scrollIntoView();", last_element_in_dom)
            time.sleep(1.0)

            new_count = len(collected_indices)
            if new_count == last_count:
                retries -= 1
            else:
                retries = 3

        return all_card_data

    def get_my_agent_card_details(self, card_wrapper_element):
        details = {
            'title': 'N/A',
            'description': 'N/A',
            'status_or_visibility': 'N/A',
            'href': 'N/A',
            'wrapper_element': card_wrapper_element
        }
        try:
            card_link_element = card_wrapper_element.find_element(*self.CARD_ROOT_LINK)
            details['title'] = card_link_element.find_element(*self.CARD_TITLE).text
            details['description'] = card_link_element.find_element(*self.CARD_DESCRIPTION).text
            details['status_or_visibility'] = card_link_element.find_element(*self.CARD_VISIBILITY_OR_STATUS).text
            details['href'] = card_link_element.get_attribute('href')
        except NoSuchElementException:
            pass
        return details

    def click_modal_cancel_button(self):
        try:
            element = self.wait_10s.until(
                EC.element_to_be_clickable(self.MODAL_CANCEL_BUTTON)
            )
            element.click()
        except TimeoutException:
            raise Exception("'Public settings' 모달의 '취소' 버튼을 찾을 수 없거나 클릭할 수 없습니다.")

    def wait_for_modal_to_disappear(self):
        try:
            self.wait_10s.until(
                EC.invisibility_of_element_located(self.MODAL_CONTAINER)
            )
            return True
        except TimeoutException:
            return False

    def _get_starter_locator(self, index):
        return (By.NAME, f"conversationStarters.{index}.value")

    def enter_starter_by_index(self, index, text):
        locator = self._get_starter_locator(index)
        try:
            if self._scroll_to_and_check_visibility(locator):
                element = self.wait_10s.until(EC.visibility_of_element_located(locator))
                element.send_keys(text + Keys.ENTER)
            else:
                raise TimeoutException
        except TimeoutException:
            raise Exception(f"'{index}'번 '시작 대화' 필드를 찾거나 입력할 수 없습니다.")

    def is_starter_displayed_by_index(self, index):
        locator = self._get_starter_locator(index)
        try:
            WebDriverWait(self.driver, 1).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False