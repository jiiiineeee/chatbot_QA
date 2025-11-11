import time

from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

from src.pages.agent_builder_page import AgentBuilderPage
from src.pages.agent_chat_page import AgentChatPage


class MyAgentPage:
    URL = "https://qatrack.elice.io/ai-helpy-chat/agent/mine"

    PAGE_HEADER = (By.XPATH, "//h6[contains(@class, 'MuiTypography-h6')]")
    CREATE_AGENT_BUTTON = (By.CSS_SELECTOR, "a[href='/ai-helpy-chat/agent/builder']")

    AGENT_LIST_CONTAINER = (By.CSS_SELECTOR, "div[data-testid='virtuoso-item-list']")
    AGENT_CARD_WRAPPERS = (By.CSS_SELECTOR, "div.MuiGrid-item[data-index]")

    CARD_ROOT_LINK = (By.CSS_SELECTOR, "a.MuiCard-root")
    CARD_TITLE = (By.CSS_SELECTOR, "p.MuiTypography-noWrap")
    CARD_DESCRIPTION = (By.CSS_SELECTOR, "p.MuiTypography-body2")
    CARD_VISIBILITY_OR_STATUS = (By.CSS_SELECTOR, "span.MuiTypography-caption")

    CARD_EDIT_BUTTON = (By.CSS_SELECTOR, "button.MuiButtonBase-root svg[data-icon='pen']")
    CARD_DELETE_BUTTON = (By.CSS_SELECTOR, "button.MuiButtonBase-root svg[data-icon='trash']")

    DELETE_MODAL_CONTAINER = (By.CSS_SELECTOR, "div.MuiDialog-container[role='presentation']")
    DELETE_MODAL_TITLE = (By.CSS_SELECTOR, "div[role='dialog'] h2.MuiDialogTitle-root")
    DELETE_MODAL_BODY = (By.CSS_SELECTOR, "div.MuiDialogContent-root")
    DELETE_MODAL_CANCEL_BUTTON = (By.XPATH, "//div[contains(@class, 'MuiDialogActions-root')]/button[1]")
    DELETE_MODAL_DELETE_BUTTON = (By.CSS_SELECTOR, "div.MuiDialogActions-root button.MuiButton-containedError")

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

    def is_delete_modal_displayed(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.DELETE_MODAL_TITLE))
            return True
        except TimeoutException:
            return False

    def click_create_agent_button(self):
        builder_url = self.URL.replace("/mine", "/builder")
        self.driver.get(builder_url)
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

    def _find_agent_card_link_by_title(self, agent_title):
        collected_indices = set()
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

                    card_link = wrapper.find_element(*self.CARD_ROOT_LINK)
                    title_element = card_link.find_element(*self.CARD_TITLE)
                    if title_element.text == agent_title:

                        return card_link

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

        raise Exception(f"'{agent_title}' 에이전트를 목록에서 찾을 수 없습니다.")

    def click_edit_agent_by_title(self, agent_title):
        card_link = self._find_agent_card_link_by_title(agent_title)
        try:
            edit_button = card_link.find_element(*self.CARD_EDIT_BUTTON)
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", edit_button)
            self.wait.until(EC.element_to_be_clickable(edit_button)).click()
            return AgentBuilderPage(self.driver)
        except NoSuchElementException:
            raise Exception(f"'{agent_title}' 에이전트를 찾았으나 '수정' 버튼을 찾지 못했습니다.")

    def click_delete_agent_by_title(self, agent_title):
        card_link = self._find_agent_card_link_by_title(agent_title)
        try:
            delete_button = card_link.find_element(*self.CARD_DELETE_BUTTON)
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", delete_button)
            self.wait.until(EC.element_to_be_clickable(delete_button)).click()
        except NoSuchElementException:
            raise Exception(f"'{agent_title}' 에이전트를 찾았으나 '삭제' 버튼을 찾지 못했습니다.")

    def click_agent_by_title(self, agent_title):
        card_link = self._find_agent_card_link_by_title(agent_title)
        try:
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", card_link)
            self.wait.until(EC.element_to_be_clickable(card_link)).click()
            return AgentChatPage(self.driver)
        except NoSuchElementException:
            raise Exception(f"'{agent_title}' 에이전트를 찾았으나 클릭할 수 없습니다.")

    def click_delete_modal_delete_button(self):
        try:
            self.wait.until(EC.element_to_be_clickable(self.DELETE_MODAL_DELETE_BUTTON)).click()
        except TimeoutException:
            raise Exception("'에이전트 삭제' 모달의 '삭제' 버튼을 찾을 수 없습니다.")

    def click_delete_modal_cancel_button(self):
        try:
            self.wait.until(EC.element_to_be_clickable(self.DELETE_MODAL_CANCEL_BUTTON)).click()
        except TimeoutException:
            raise Exception("'에이전트 삭제' 모달의 '취소' 버튼을 찾을 수 없습니다.")

    def wait_for_delete_modal_to_disappear(self):
        try:
            self.wait.until(EC.invisibility_of_element_located(self.DELETE_MODAL_CONTAINER))
            return True
        except TimeoutException:
            return False

    def get_header_text(self):
        try:
            element = self.wait.until(EC.visibility_of_element_located(self.PAGE_HEADER))
            return element.text
        except TimeoutException:
            return None

    def get_create_button_text(self):
        try:
            element = self.wait.until(EC.visibility_of_element_located(self.CREATE_AGENT_BUTTON))
            return element.text
        except TimeoutException:
            return None

    def open_delete_modal_by_title(self, agent_title):
        index_str = self._find_agent_index_by_title(agent_title)
        try:
            card_link = self._get_card_link_by_index(index_str)
            delete_button = card_link.find_element(*self.CARD_DELETE_BUTTON)

            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", delete_button)
            self.wait.until(EC.element_to_be_clickable(delete_button)).click()

            self.wait.until(EC.visibility_of_element_located(self.DELETE_MODAL_TITLE))
        except (NoSuchElementException, TimeoutException):
            raise Exception(f"'{agent_title}' (index {index_str}) 에이전트의 '삭제' 버튼을 클릭하거나 모달을 열 수 없습니다.")

    def get_delete_modal_title_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.DELETE_MODAL_TITLE)).text
        except TimeoutException:
            return None

    def get_delete_modal_body_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.DELETE_MODAL_BODY)).text
        except TimeoutException:
            return None

    def get_delete_modal_cancel_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.DELETE_MODAL_CANCEL_BUTTON)).text
        except TimeoutException:
            return None

    def get_delete_modal_delete_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.DELETE_MODAL_DELETE_BUTTON)).text
        except TimeoutException:
            return None