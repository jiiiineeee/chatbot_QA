from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException


class AgentChatPage:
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
        self.driver = driver
        self.wait_10s = WebDriverWait(self.driver, 10)
        self.wait_60s = WebDriverWait(self.driver, 60)

        try:
            self.wait_10s.until(EC.visibility_of_element_located(self.CHAT_INPUT))
        except TimeoutException:
            raise TimeoutException("채팅 페이지로 이동하지 못했거나, 채팅 입력창을 찾지 못했습니다.")

    def is_agent_name_displayed(self):
        try:
            return self.wait_10s.until(EC.visibility_of_element_located(self.AGENT_HEADER_NAME)).is_displayed()
        except TimeoutException:
            raise TimeoutException("에이전트 채팅 페이지의 헤더 이름이 표시되지 않았습니다.")

    def is_starting_conversation_displayed(self):
        try:
            return self.wait_10s.until(
                EC.visibility_of_element_located(self.STARTING_CONVERSATION_CONTAINER)).is_displayed()
        except TimeoutException:
            raise TimeoutException("시작 대화 컨테이너가 표시되지 않았습니다.")

    def is_chat_input_displayed(self):
        try:
            return self.wait_10s.until(EC.visibility_of_element_located(self.CHAT_INPUT)).is_displayed()
        except TimeoutException:
            raise TimeoutException("채팅 입력창이 표시되지 않았습니다.")

    def is_submit_button_displayed(self):
        try:
            return self.wait_10s.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "button[aria-label='보내기']"))).is_displayed()
        except TimeoutException:
            raise TimeoutException("메시지 전송 버튼이 표시되지 않았습니다.")

    def get_initial_response_count(self):
        return len(self.driver.find_elements(*self.ASSISTANT_RESPONSE_ARTICLE))

    def send_message(self, message):
        try:
            input_el = self.wait_10s.until(EC.visibility_of_element_located(self.CHAT_INPUT))
            input_el.clear()
            input_el.send_keys(message)

            submit_el = self.wait_10s.until(EC.element_to_be_clickable(self.SUBMIT_BUTTON_ENABLED))
            submit_el.click()
        except TimeoutException:
            raise TimeoutException("채팅 입력창을 찾거나 전송 버튼이 활성화되지 않았습니다.")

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
        except TimeoutException:
            raise TimeoutException(f"최종 응답이 지정된 시간({timeout}s) 내에 도착하지 않았습니다.")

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