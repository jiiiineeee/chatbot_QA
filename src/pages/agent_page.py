import logging
import os
import time

from dotenv import load_dotenv
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException

from src.pages.agent_builder_page import AgentBuilderPage
from src.pages.agent_chat_page import AgentChatPage
from src.utils.page_helpers import find_agent_card_link_by_title
from src.pages.base_page import BasePage


class AgentPage(BasePage):
    PAGE_HEADER = (By.XPATH,
                   "//a[@href='/ai-helpy-chat/agent/mine']/ancestor::div[contains(@class, 'MuiStack-root')]/preceding-sibling::h2")
    PAGE_TITLE = (By.XPATH, "//h6[contains(@class, 'MuiTypography-h6')]")
    SEARCH_INPUT = (By.XPATH, "//input[contains(@class, 'MuiInputBase-input')]")

    AGENT_CARD_WRAPPERS = (By.CSS_SELECTOR, "div.virtuoso-grid-item[data-index]")

    CARD_ROOT_LINK = (By.CSS_SELECTOR, "a.MuiCard-root")
    CARD_TITLE = (By.CSS_SELECTOR, "p.MuiTypography-noWrap")
    CARD_DESCRIPTION = (By.CSS_SELECTOR, "p.css-18nvgem")
    CARD_AUTHOR = (By.CSS_SELECTOR, "span.css-tv41sw")

    CARD_MENU_BUTTON = (By.CSS_SELECTOR, "button[aria-label='menu']")
    POPOVER_EDIT_BUTTON = (By.XPATH, "//li[@role='menuitem' and normalize-space()='편집']")
    POPOVER_DELETE_BUTTON = (By.XPATH, "//li[@role='menuitem' and normalize-space()='삭제']")
    DELETE_CONFIRM_DIALOG_TITLE = (By.XPATH, "//h2[text()='에이전트 삭제']")
    DIALOG_CONFIRM_DELETE_BUTTON = (
        By.XPATH, "//div[contains(@class, 'MuiDialogActions-root')]//button[normalize-space()='삭제']")
    ERROR_SNACKBAR = (By.CSS_SELECTOR, "div.notistack-MuiContent-error")

    def __init__(self, driver):
        super().__init__(driver)
        load_dotenv()
        base_url = os.getenv("BASE_URL")
        if not base_url:
            raise ValueError("BASE_URL이 .env 파일에 설정되지 않았습니다.")
        self.url = f"{base_url}/ai-helpy-chat/agent"
        logging.basicConfig(level=logging.INFO)


    def load(self):
        self.load_url(self.url)
        self.wait_visible(self.PAGE_HEADER, "페이지 헤더")

    def get_all_agent_card_data(self):
        collected_indices = set()
        all_card_data = []
        retries = 3

        self.wait_visible(self.AGENT_CARD_WRAPPERS, "에이전트 카드 래퍼")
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
                    details = self.get_agent_card_details(wrapper)
                    details['data-index'] = index_str
                    all_card_data.append(details)
                except (NoSuchElementException, StaleElementReferenceException):
                    continue

            try:
                last_element_in_dom = current_wrappers[-1]
                self.driver.execute_script("arguments[0].scrollIntoView();", last_element_in_dom)
                # 가상 스크롤로 새 아이템이 로드될 때까지 잠시 대기
                time.sleep(0.5)

            except (IndexError, StaleElementReferenceException):
                pass

            new_count = len(collected_indices)
            logging.info(f"스크롤 다운: 현재까지 수집된 에이전트 수 = {new_count}")

            if new_count == last_count:
                retries -= 1
            else:
                retries = 3

        return all_card_data

    def get_agent_card_details(self, card_wrapper_element):
        details = {
            'title': 'N/A', 'description': 'N/A',
            'author': 'N/A', 'href': 'N/A'
        }
        try:
            card_link_element = card_wrapper_element.find_element(*self.CARD_ROOT_LINK)
            details['title'] = self.find(self.CARD_TITLE, "카드 제목", card_link_element).text
            details['description'] = self.find(self.CARD_DESCRIPTION, "카드 설명", card_link_element).text
            details['author'] = self.find(self.CARD_AUTHOR, "카드 작성자", card_link_element).text
            details['href'] = card_link_element.get_attribute('href')
        except (NoSuchElementException, StaleElementReferenceException):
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
            actions = ActionChains(self.driver)
            actions.move_to_element(card_link).perform()

            self.click(self.CARD_MENU_BUTTON, "카드 메뉴 버튼")
            self.click(self.POPOVER_EDIT_BUTTON, "수정 버튼")

            return AgentBuilderPage(self.driver)
        except Exception as e:
            self.handle_exception(e, f"'{agent_title}' 에이전트 수정")

    def click_delete_agent_by_title(self, agent_title):
        card_link = self._find_agent_card_link_by_title(agent_title)
        try:
            actions = ActionChains(self.driver)
            actions.move_to_element(card_link).perform()

            self.click(self.CARD_MENU_BUTTON, "카드 메뉴 버튼")
            self.click(self.POPOVER_DELETE_BUTTON, "삭제 버튼")
            self.wait_visible(self.DELETE_CONFIRM_DIALOG_TITLE, "삭제 확인 다이얼로그")
            self.click(self.DIALOG_CONFIRM_DELETE_BUTTON, "최종 삭제 버튼")

            return self

        except Exception as e:
            self.handle_exception(e, f"'{agent_title}' 에이전트 삭제")

    def click_agent_by_title(self, agent_title):
        card_link = self._find_agent_card_link_by_title(agent_title)
        try:
            actions = ActionChains(self.driver)
            actions.move_to_element(card_link).click().perform()

            return AgentChatPage(self.driver)
        except Exception as e:
            self.handle_exception(e, f"'{agent_title}' 에이전트 클릭")

    def wait_for_and_get_error_snackbar_text(self, timeout=10):
        try:
            snackbar = self.wait_visible(self.ERROR_SNACKBAR, "에러 스낵바", timeout)
            WebDriverWait(self.driver, timeout).until(
                lambda driver: snackbar.text.strip() != ""
            )
            return snackbar.text
        except Exception as e:
            self.handle_exception(e, "에러 스낵바 텍스트 가져오기")

    def search_agent(self, search_term):
        self.send_keys(self.SEARCH_INPUT, search_term, "에이전트 검색")
        try:
            first_card = self.find(self.AGENT_CARD_WRAPPERS, "첫번째 카드", timeout=3)
            self.wait.until(EC.staleness_of(first_card))
        except Exception:
            pass

    def get_page_title(self):
        return self.wait_visible(self.PAGE_TITLE, "페이지 제목").text

    def get_page_header(self):
        return self.wait_visible(self.PAGE_HEADER, "페이지 헤더").text

    def get_my_agents_tab_text(self):
        return self.wait_visible((By.CSS_SELECTOR, "a[href='/ai-helpy-chat/agent/mine']"), "'My Agents' 탭").text

    def get_create_tab_text(self):
        return self.wait_visible((By.CSS_SELECTOR, "a[href='/ai-helpy-chat/agent/builder']"), "'Create' 탭").text

    def get_search_placeholder_text(self):
        return self.find(self.SEARCH_INPUT, "검색창").get_attribute("placeholder")
