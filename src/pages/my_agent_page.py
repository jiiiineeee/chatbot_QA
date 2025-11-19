import logging
import os
import time
from dotenv import load_dotenv

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

from src.pages.agent_builder_page import AgentBuilderPage
from src.pages.agent_chat_page import AgentChatPage
from src.utils.page_helpers import find_agent_card_link_by_title


class MyAgentPage:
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
        load_dotenv()
        base_url = os.getenv("BASE_URL")
        if not base_url:
            raise ValueError("BASE_URL이 .env 파일에 설정되지 않았습니다.")
        self.url = f"{base_url}/ai-helpy-chat/agent/mine"
        logging.basicConfig(level=logging.INFO)

    def load(self):
        self.driver.get(self.url)
        try:
            self.wait.until(EC.presence_of_element_located(self.PAGE_HEADER))
            self.wait.until(EC.presence_of_element_located(self.CREATE_AGENT_BUTTON))
        except TimeoutException:
            raise TimeoutException("MyAgentPage를 로드하지 못했거나, 페이지 헤더 또는 Create 버튼을 찾지 못했습니다.")

    def wait_for_header_text_to_be(self, text):
        try:
            self.wait.until(EC.text_to_be_present_in_element(self.PAGE_HEADER, text))
        except TimeoutException:
            raise TimeoutException(f"MyAgentPage의 헤더가 '{text}'(으)로 변경되지 않았습니다.")

    def is_header_displayed(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.PAGE_HEADER)).is_displayed()
        except TimeoutException:
            raise TimeoutException("MyAgentPage의 헤더가 표시되지 않았습니다.")

    def is_create_button_displayed(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.CREATE_AGENT_BUTTON)).is_displayed()
        except TimeoutException:
            raise TimeoutException("MyAgentPage의 '에이전트 만들기' 버튼이 표시되지 않았습니다.")

    def is_agent_list_container_present(self):
        try:
            self.wait.until(EC.presence_of_element_located(self.AGENT_LIST_CONTAINER))
            return True
        except TimeoutException:
            raise TimeoutException("에이전트 목록 컨테이너가 존재하지 않습니다.")

    def is_delete_modal_displayed(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.DELETE_MODAL_TITLE))
            return True
        except TimeoutException:
            raise TimeoutException("삭제 확인 모달이 표시되지 않았습니다.")

    def click_create_agent_button(self):
        try:
            self.wait.until(EC.element_to_be_clickable(self.CREATE_AGENT_BUTTON)).click()
            expected_url_part = "/builder"
            self.wait.until(EC.url_contains(expected_url_part))
            agent_builder_page = AgentBuilderPage(self.driver)
            agent_builder_page.wait_for_form_to_load()
            return agent_builder_page
        except TimeoutException:
            current_url = self.driver.current_url
            raise TimeoutException(f"Create Agent 버튼 클릭 실패 또는 페이지 로드 타임아웃. 현재 URL: {current_url}")

    def get_all_my_agent_card_data(self):
        collected_indices = set()
        all_card_data = []
        retries = 3

        self.wait.until(EC.presence_of_element_located(self.AGENT_CARD_WRAPPERS))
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

            try:
                last_element_in_dom = current_wrappers[-1]
                self.driver.execute_script("arguments[0].scrollIntoView();", last_element_in_dom)
                time.sleep(0.5)
            except IndexError:
                pass

            new_count = len(collected_indices)
            logging.info(f"스크롤 다운: 현재까지 수집된 에이전트 수 = {new_count}")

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
        return find_agent_card_link_by_title(
            self.driver,
            agent_title,
            self.AGENT_CARD_WRAPPERS,
            self.CARD_ROOT_LINK,
            self.CARD_TITLE
        )

    def click_edit_agent_by_title(self, agent_title):
        card_link = self._find_agent_card_link_by_title(agent_title)
        try:
            edit_button = card_link.find_element(*self.CARD_EDIT_BUTTON)
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", edit_button)
            self.wait.until(EC.element_to_be_clickable(edit_button)).click()
            agent_builder_page = AgentBuilderPage(self.driver)
            agent_builder_page.wait_for_form_to_load()
            return agent_builder_page
        except (NoSuchElementException, TimeoutException):
            raise NoSuchElementException(f"'{agent_title}' 에이전트를 찾았으나 '수정' 버튼을 찾지 못했거나, 수정 페이지가 로드되지 않았습니다.")

    def click_delete_agent_by_title(self, agent_title):
        card_link = self._find_agent_card_link_by_title(agent_title)
        try:
            delete_button = card_link.find_element(*self.CARD_DELETE_BUTTON)
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", delete_button)
            self.wait.until(EC.element_to_be_clickable(delete_button)).click()
        except (NoSuchElementException, TimeoutException):
            raise NoSuchElementException(f"'{agent_title}' 에이전트를 찾았으나 '삭제' 버튼을 찾지 못했습니다.")

    def click_agent_by_title(self, agent_title):
        card_link = self._find_agent_card_link_by_title(agent_title)
        try:
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", card_link)
            self.wait.until(EC.element_to_be_clickable(card_link)).click()
            return AgentChatPage(self.driver)
        except (NoSuchElementException, TimeoutException):
            raise NoSuchElementException(f"'{agent_title}' 에이전트를 찾았으나 클릭할 수 없습니다.")

    def click_delete_modal_delete_button(self):
        try:
            self.wait.until(EC.element_to_be_clickable(self.DELETE_MODAL_DELETE_BUTTON)).click()
        except TimeoutException:
            raise TimeoutException("'에이전트 삭제' 모달의 '삭제' 버튼을 찾을 수 없습니다.")

    def click_delete_modal_cancel_button(self):
        try:
            self.wait.until(EC.element_to_be_clickable(self.DELETE_MODAL_CANCEL_BUTTON)).click()
        except TimeoutException:
            raise TimeoutException("'에이전트 삭제' 모달의 '취소' 버튼을 찾을 수 없습니다.")

    def wait_for_delete_modal_to_disappear(self):
        try:
            self.wait.until(EC.invisibility_of_element_located(self.DELETE_MODAL_CONTAINER))
            return True
        except TimeoutException:
            raise TimeoutException("삭제 확인 모달이 사라지지 않았습니다.")

    def get_header_text(self):
        try:
            element = self.wait.until(EC.visibility_of_element_located(self.PAGE_HEADER))
            return element.text
        except TimeoutException:
            raise TimeoutException("MyAgentPage의 헤더 텍스트를 찾을 수 없습니다.")

    def get_create_button_text(self):
        try:
            element = self.wait.until(EC.visibility_of_element_located(self.CREATE_AGENT_BUTTON))
            return element.text
        except TimeoutException:
            raise TimeoutException("MyAgentPage의 '에이전트 만들기' 버튼 텍스트를 찾을 수 없습니다.")

    def get_delete_modal_title_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.DELETE_MODAL_TITLE)).text
        except TimeoutException:
            raise TimeoutException("삭제 확인 모달의 제목을 찾을 수 없습니다.")

    def get_delete_modal_body_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.DELETE_MODAL_BODY)).text
        except TimeoutException:
            raise TimeoutException("삭제 확인 모달의 본문 텍스트를 찾을 수 없습니다.")

    def get_delete_modal_cancel_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.DELETE_MODAL_CANCEL_BUTTON)).text
        except TimeoutException:
            raise TimeoutException("삭제 확인 모달의 '취소' 버튼 텍스트를 찾을 수 없습니다.")

    def get_delete_modal_delete_text(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.DELETE_MODAL_DELETE_BUTTON)).text
        except TimeoutException:
            raise TimeoutException("삭제 확인 모달의 '삭제' 버튼 텍스트를 찾을 수 없습니다.")
