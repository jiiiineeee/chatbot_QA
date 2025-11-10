import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
from src.utils.helpers import login

class ChatHistoryPage:
    URL = "https://qatrack.elice.io/ai-helpy-chat"

    CHAT_INPUT = (By.CSS_SELECTOR, "textarea[placeholder*='메시지']")
    WELCOME_TEXT = (By.XPATH, "//*[contains(text(), '헬피는 똑똑하고 친절한')]")
    CHAT_HISTORY = (By.CSS_SELECTOR, "a[data-index]") 
    NEW_CHAT_BUTTON = (By.XPATH, "//span[contains(text(),'새 대화')]/ancestor::a")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def load(self):
        self.driver.get(self.URL)
        login(self.driver)
        try:
            self.wait.until(
                EC.any_of(
                    EC.visibility_of_element_located(self.CHAT_INPUT),
                    EC.visibility_of_element_located(self.WELCOME_TEXT)
                )
            )
            print("Helpy Chat  페이지 로드 완료")
        except TimeoutException:
            print("Helpy Chat 메인 페이지 로드 실패: 요소 미확인")

    def get_all_histories(self):
        try:
            self.wait.until(EC.presence_of_all_elements_located(self.CHAT_HISTORY))
            histories = self.driver.find_elements(*self.CHAT_HISTORY)
            print(f"현재 표시된 실제 히스토리 개수: {len(histories)}")
            return histories
        except TimeoutException:
            print("히스토리 목록을 찾지 못했습니다.")
            return []

    def click_new_chat(self):
        try:
            new_chat_btn = self.wait.until(
                EC.element_to_be_clickable(self.NEW_CHAT_BUTTON)
            )
            self.driver.execute_script("arguments[0].click();", new_chat_btn)
            print("[STEP] 새 대화 버튼 클릭 완료")
            time.sleep(2)
        except TimeoutException:
            print("[ERROR] 새 대화 버튼을 찾지 못했지만, 메시지 전송으로 히스토리 자동 생성 가능")

    def send_message(self, text: str):
        try:
            chat_input = self.wait.until(
                EC.element_to_be_clickable(self.CHAT_INPUT)
            )
            chat_input.send_keys(text)
            chat_input.send_keys(Keys.ENTER)
            print(f"메시지 전송 완료: {text}")
            time.sleep(3)
        except TimeoutException:
            print("[ERROR] 메시지 입력창을 찾지 못했습니다.")
