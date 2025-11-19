from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from src.pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class AgentChatPage(BasePage):
    CHAT_INPUT = (By.CSS_SELECTOR, 'textarea[placeholder="메시지를 입력해 주세요."]')
    SUBMIT_BUTTON_ENABLED = (By.CSS_SELECTOR, "button[aria-label='보내기']:not([disabled])")

    AGENT_HEADER_NAME = (By.CSS_SELECTOR, 'h6.css-on088v')
    STARTING_CONVERSATION_CONTAINER = (By.CSS_SELECTOR, 'div.css-143xypo')

    STATUS_WEB_SEARCH = (By.XPATH, "//p[contains(text(), '검색 및 결과 생성 중...')]")
    STATUS_WEB_BROWSING = (By.XPATH, "//p[contains(text(), '내용을 탐색하고 분석하는 중...')]")
    STATUS_CODE_EXECUTION = (By.XPATH, "//p[contains(text(), '코드 실행 중:')]")
    STATUS_IMAGE_GENERATION = (By.XPATH, "//p[contains(text(), '프롬프트로부터 이미지 생성 중:')]")
    ASSISTANT_RESPONSE_ARTICLE = (By.CSS_SELECTOR, 'div.aichatkit-md[data-status="complete"]')

    def __init__(self, driver):
        super().__init__(driver)
        self.wait_visible(self.CHAT_INPUT, "채팅 입력창")

    def get_agent_name(self):
        return self.wait_visible(self.AGENT_HEADER_NAME, "에이전트 헤더 이름").text

    def is_starting_conversation_displayed(self):
        return self.wait_visible(self.STARTING_CONVERSATION_CONTAINER, "시작 대화 컨테이너").is_displayed()

    def is_chat_input_displayed(self):
        return self.wait_visible(self.CHAT_INPUT, "채팅 입력창").is_displayed()

    def is_submit_button_displayed(self):
        return self.find((By.CSS_SELECTOR, "button[aria-label='보내기']"), "메시지 전송 버튼").is_displayed()

    def get_initial_response_count(self):
        return len(self.driver.find_elements(*self.ASSISTANT_RESPONSE_ARTICLE))

    def send_message(self, message):
        self.send_keys(self.CHAT_INPUT, message, "채팅 메시지 입력")
        self.click(self.SUBMIT_BUTTON_ENABLED, "전송 버튼")

    def wait_for_status_message(self, status_locator, timeout=20):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(status_locator)
            )
            return True
        except TimeoutException:
            raise TimeoutException(f"상태 메시지({status_locator})가 지정된 시간({timeout}s) 내에 표시되지 않았습니다.")

    def wait_for_final_response(self, initial_count, timeout=60):
        try:
            WebDriverWait(self.driver, timeout).until(
                self._wait_for_new_response(initial_count)
            )
            return True
        except Exception as e:
            self.handle_exception(e, "최종 응답 대기")

    def _wait_for_new_response(self, initial_count):
        def _check(driver):
            try:
                all_responses = driver.find_elements(*self.ASSISTANT_RESPONSE_ARTICLE)
                if len(all_responses) > initial_count:
                    last_response = all_responses[-1]
                    if last_response.is_displayed():
                        return True
            except StaleElementReferenceException:
                return False
            return False

        return _check