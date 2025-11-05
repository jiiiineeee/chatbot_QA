import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException


# Keys는 더 이상 필요 없습니다.

class AgentPage:
    URL = "https://qatrack.elice.io/ai-helpy-chat/agent"
    PAGE_HEADER = (By.XPATH, "//h2[text()='에이전트 탐색']")
    AGENT_CARD_WRAPPERS = (By.CSS_SELECTOR, "div.virtuoso-grid-item[data-index]")
    CARD_ROOT_LINK = (By.CSS_SELECTOR, "a.MuiCard-root")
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

    def get_all_agent_card_data(self):
        """
        현재 DOM의 마지막 요소를 'scrollIntoView'로 스크롤하며
        고유 'data-index'를 기준으로 모든 에이전트 카드의 데이터를 수집합니다.

        :return: (list) 카드 상세 정보가 담긴 딕셔너리 리스트
        """

        collected_indices = set()
        all_card_data = []

        # 새 아이템이 수집되지 않을 경우를 대비한 재시도 카운터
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

                    details = self.get_agent_card_details(wrapper)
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
                retries = 3  # 새 아이템을 찾았으므로 재시도 카운트 초기화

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
        except NoSuchElementException:
            pass
        return details