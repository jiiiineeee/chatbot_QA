import logging
import os
import time
from dotenv import load_dotenv

from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By

from src.pages.agent_builder_page import AgentBuilderPage
from src.pages.agent_chat_page import AgentChatPage
from src.utils.page_helpers import find_agent_card_link_by_title
from src.pages.base_page import BasePage


class MyAgentPage(BasePage):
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
        super().__init__(driver)
        load_dotenv()
        base_url = os.getenv("BASE_URL")
        if not base_url:
            raise ValueError("BASE_URL이 .env 파일에 설정되지 않았습니다.")
        self.url = f"{base_url}/ai-helpy-chat/agent/mine"
        logging.basicConfig(level=logging.INFO)

    def load(self):
        self.load_url(self.url)
        self.wait_visible(self.PAGE_HEADER, "페이지 헤더")
        self.wait_visible(self.CREATE_AGENT_BUTTON, "에이전트 만들기 버튼")

    def wait_for_header_text_to_be(self, text):
        try:
            self.wait.until(EC.text_to_be_present_in_element(self.PAGE_HEADER, text))
        except Exception as e:
            self.handle_exception(e, f"헤더 텍스트 '{text}' 대기")

    def is_header_displayed(self):
        return self.wait_visible(self.PAGE_HEADER, "페이지 헤더").is_displayed()

    def is_create_button_displayed(self):
        return self.wait_visible(self.CREATE_AGENT_BUTTON, "에이전트 만들기 버튼").is_displayed()

    def is_agent_list_container_present(self):
        return self.find(self.AGENT_LIST_CONTAINER, "에이전트 목록 컨테이너") is not None

    def is_delete_modal_displayed(self):
        return self.wait_visible(self.DELETE_MODAL_TITLE, "삭제 확인 모달").is_displayed()

    def click_create_agent_button(self):
        self.click(self.CREATE_AGENT_BUTTON, "에이전트 만들기 버튼")
        try:
            self.wait.until(EC.url_contains("/builder"))
        except Exception as e:
            self.handle_exception(e, "빌더 URL로 변경 대기")
        agent_builder_page = AgentBuilderPage(self.driver)
        agent_builder_page.wait_for_form_to_load()
        return agent_builder_page

    def get_all_my_agent_card_data(self):
        collected_indices = set()
        all_card_data = []
        retries = 3

        try:
            self.wait.until(EC.presence_of_element_located(self.AGENT_CARD_WRAPPERS))
        except Exception as e:
            self.handle_exception(e, "에이전트 카드 래퍼 대기")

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
        except Exception as e:
            self.handle_exception(e, f"'{agent_title}' 에이전트 수정")

    def click_delete_agent_by_title(self, agent_title):
        card_link = self._find_agent_card_link_by_title(agent_title)
        try:
            delete_button = card_link.find_element(*self.CARD_DELETE_BUTTON)
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", delete_button)
            self.wait.until(EC.element_to_be_clickable(delete_button)).click()
        except Exception as e:
            self.handle_exception(e, f"'{agent_title}' 에이전트 삭제")

    def click_agent_by_title(self, agent_title):
        card_link = self._find_agent_card_link_by_title(agent_title)
        try:
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", card_link)
            self.wait.until(EC.element_to_be_clickable(card_link)).click()
            return AgentChatPage(self.driver)
        except Exception as e:
            self.handle_exception(e, f"'{agent_title}' 에이전트 클릭")

    def click_delete_modal_delete_button(self):
        self.click(self.DELETE_MODAL_DELETE_BUTTON, "삭제 모달의 삭제 버튼")

    def click_delete_modal_cancel_button(self):
        self.click(self.DELETE_MODAL_CANCEL_BUTTON, "삭제 모달의 취소 버튼")

    def wait_for_delete_modal_to_disappear(self):
        try:
            self.wait.until(EC.invisibility_of_element_located(self.DELETE_MODAL_CONTAINER))
            return True
        except Exception as e:
            self.handle_exception(e, "삭제 모달 사라짐 대기")

    def get_header_text(self):
        return self.wait_visible(self.PAGE_HEADER, "페이지 헤더").text

    def get_create_button_text(self):
        return self.wait_visible(self.CREATE_AGENT_BUTTON, "에이전트 만들기 버튼").text

    def get_delete_modal_title_text(self):
        return self.wait_visible(self.DELETE_MODAL_TITLE, "삭제 모달 제목").text

    def get_delete_modal_body_text(self):
        return self.wait_visible(self.DELETE_MODAL_BODY, "삭제 모달 본문").text

    def get_delete_modal_cancel_text(self):
        return self.wait_visible(self.DELETE_MODAL_CANCEL_BUTTON, "삭제 모달 취소 버튼").text

    def get_delete_modal_delete_text(self):
        return self.wait_visible(self.DELETE_MODAL_DELETE_BUTTON, "삭제 모달 삭제 버튼").text
