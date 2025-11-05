import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException


class AgentPage:
    URL = "https://qatrack.elice.io/ai-helpy-chat/agent"

    PAGE_SCROLLER = (By.CSS_SELECTOR, 'div[data-testid="virtuoso-scroller"]')
    AGENT_CARDS = (By.CSS_SELECTOR, "a.MuiCard-root")
    PAGE_HEADER = (By.XPATH, "//h2[text()='에이전트 탐색']")

    CARD_TITLE = (By.CSS_SELECTOR, "p.MuiTypography-noWrap")
    CARD_DESCRIPTION = (By.CSS_SELECTOR, "p.css-18nvgem")
    CARD_AUTHOR = (By.CSS_SELECTOR, "span.css-tv41sw")

    def __init__(self, driver):
        self.driver = driver

    def load(self):
        self.driver.get(self.URL)
        try:
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.PAGE_HEADER)
            )
        except TimeoutException:
            raise Exception("AI 에이전트 목록 페이지를 로드하지 못했거나, 페이지 헤더를 찾지 못했습니다.")

    def get_all_agent_cards(self):
        wait = WebDriverWait(self.driver, 5)

        try:
            scroll_container = self.driver.find_element(*self.PAGE_SCROLLER)
        except NoSuchElementException:
            return []

        while True:
            try:
                initial_card_count = len(self.driver.find_elements(*self.AGENT_CARDS))

                self.driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", scroll_container)

                wait.until(
                    lambda driver: len(driver.find_elements(*self.AGENT_CARDS)) > initial_card_count
                )
                time.sleep(0.5)
            except TimeoutException:
                break
            except Exception:
                break

        return self.driver.find_elements(*self.AGENT_CARDS)

    def get_agent_card_details(self, agent_card_element):
        details = {
            'title': 'N/A',
            'description': 'N/A',
            'author': 'N/A',
            'element': agent_card_element
        }
        try:
            details['title'] = agent_card_element.find_element(*self.CARD_TITLE).text
            details['description'] = agent_card_element.find_element(*self.CARD_DESCRIPTION).text
            details['author'] = agent_card_element.find_element(*self.CARD_AUTHOR).text
        except NoSuchElementException:
            pass

        return details