import logging
import os
import time

from dotenv import load_dotenv
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, StaleElementReferenceException

from src.pages.agent_builder_page import AgentBuilderPage
from src.pages.agent_chat_page import AgentChatPage
from src.utils.page_helpers import find_agent_card_link_by_title


class AgentPage:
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
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        self.short_wait = WebDriverWait(self.driver, 3)
        load_dotenv()
        base_url = os.getenv("BASE_URL")
        if not base_url:
            raise ValueError("BASE_URL이 .env 파일에 설정되지 않았습니다.")
        self.url = f"{base_url}/ai-helpy-chat/agent"
        logging.basicConfig(level=logging.INFO)


    def load(self):
        self.driver.get(self.url)
        try:
            self.wait.until(
                EC.presence_of_element_located(self.PAGE_HEADER)
            )
        except TimeoutException:
            raise TimeoutException("AI 에이전트 목록 페이지를 로드하지 못했거나, 페이지 헤더를 찾지 못했습니다.")

    def get_all_agent_card_data(self):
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
            details['title'] = card_link_element.find_element(*self.CARD_TITLE).text
            details['description'] = card_link_element.find_element(*self.CARD_DESCRIPTION).text
            details['author'] = card_link_element.find_element(*self.CARD_AUTHOR).text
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

            menu_button = self.wait.until(EC.element_to_be_clickable(self.CARD_MENU_BUTTON))
            menu_button.click()

            popover_edit_button = self.wait.until(
                EC.element_to_be_clickable(self.POPOVER_EDIT_BUTTON)
            )
            popover_edit_button.click()

            return AgentBuilderPage(self.driver)
        except (NoSuchElementException, StaleElementReferenceException, TimeoutException):
            raise TimeoutException(f"'{agent_title}' 에이전트의 '수정' 버튼을 찾거나 클릭할 수 없습니다.")

    def click_delete_agent_by_title(self, agent_title):
        card_link = self._find_agent_card_link_by_title(agent_title)
        try:
            actions = ActionChains(self.driver)
            actions.move_to_element(card_link).perform()

            menu_button = self.wait.until(EC.element_to_be_clickable(self.CARD_MENU_BUTTON))
            menu_button.click()

            popover_delete_button = self.wait.until(
                EC.element_to_be_clickable(self.POPOVER_DELETE_BUTTON)
            )
            popover_delete_button.click()

            self.wait.until(
                EC.visibility_of_element_located(self.DELETE_CONFIRM_DIALOG_TITLE)
            )

            dialog_delete_button = self.wait.until(
                EC.element_to_be_clickable(self.DIALOG_CONFIRM_DELETE_BUTTON)
            )
            dialog_delete_button.click()

            return self

        except (NoSuchElementException, StaleElementReferenceException, TimeoutException) as e:
            raise TimeoutException(f"'{agent_title}' 에이전트의 '삭제' 프로세스를 완료하지 못했습니다: {e}")

    def click_agent_by_title(self, agent_title):
        card_link = self._find_agent_card_link_by_title(agent_title)
        try:
            actions = ActionChains(self.driver)
            actions.move_to_element(card_link).click().perform()

            return AgentChatPage(self.driver)
        except (NoSuchElementException, StaleElementReferenceException):
            raise NoSuchElementException(f"'{agent_title}' 에이전트를 찾았으나 클릭할 수 없습니다.")

    def wait_for_and_get_error_snackbar_text(self, timeout=10):
        try:
            snackbar = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(self.ERROR_SNACKBAR)
            )

            WebDriverWait(self.driver, timeout).until(
                lambda driver: snackbar.text.strip() != ""
            )

            return snackbar.text

        except TimeoutException:
            raise TimeoutException("에러 스낵바가 지정된 시간 내에 나타나지 않았습니다.")

    def search_agent(self, search_term):
        try:
            search_input = self.wait.until(
                EC.visibility_of_element_located(self.SEARCH_INPUT)
            )
            search_input.clear()
            search_input.send_keys(search_term)

            try:
                first_card = self.short_wait.until(EC.presence_of_element_located(self.AGENT_CARD_WRAPPERS))
                self.short_wait.until(EC.staleness_of(first_card))
            except TimeoutException:
                pass

        except TimeoutException:
            raise TimeoutException("에이전트 검색창을 찾을 수 없습니다.")

    def get_page_title(self):
        try:
            element = self.wait.until(EC.visibility_of_element_located(self.PAGE_TITLE))
            return element.text
        except TimeoutException:
            raise TimeoutException("페이지 제목을 찾을 수 없습니다.")

    def get_page_header(self):
        try:
            element = self.wait.until(EC.visibility_of_element_located(self.PAGE_HEADER))
            return element.text
        except TimeoutException:
            raise TimeoutException("페이지 헤더를 찾을 수 없습니다.")

    def get_my_agents_tab_text(self):
        try:
            element = self.wait.until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, "a[href='/ai-helpy-chat/agent/mine']")))
            return element.text
        except TimeoutException:
            raise TimeoutException("'My Agents' 탭을 찾을 수 없습니다.")

    def get_create_tab_text(self):
        try:
            element = self.wait.until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, "a[href='/ai-helpy-chat/agent/builder']")))
            return element.text
        except TimeoutException:
            raise TimeoutException("'Create' 탭을 찾을 수 없습니다.")

    def get_search_placeholder_text(self):
        try:
            element = self.wait.until(EC.visibility_of_element_located(self.SEARCH_INPUT))
            return element.get_attribute("placeholder")
        except TimeoutException:
            raise TimeoutException("검색창을 찾을 수 없습니다.")
