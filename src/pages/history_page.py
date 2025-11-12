import time
import platform
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from src.utils.helpers import login


class ChatHistoryPage:
    URL = "https://qatrack.elice.io/ai-helpy-chat"

    CHAT_INPUT = (By.CSS_SELECTOR, "textarea[placeholder*='메시지']")
    WELCOME_TEXT = (By.XPATH, "//*[contains(text(), '헬피는 똑똑하고 친절한')]")
    CHAT_HISTORY = (By.CSS_SELECTOR, "a[data-index]")
    NEW_CHAT_BUTTON = (By.XPATH, "//span[contains(text(),'새 대화')]/ancestor::a")
    ELLIPSIS_ICON = (By.CSS_SELECTOR, "svg[data-icon='ellipsis-vertical']")

    HISTORY_TITLE = (By.CSS_SELECTOR, "span.MuiTypography-root.MuiTypography-body1.MuiListItemText-primary")
    EDIT_ICON = (By.CSS_SELECTOR, "svg[data-icon='pen-to-square']")
    TITLE_INPUT = (By.CSS_SELECTOR, "input[name='name']")
    SAVE_BUTTON = (By.XPATH, "//button[normalize-space()='저장']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.actions = ActionChains(driver)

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
            print("Helpy Chat 페이지 로드 완료")
        except TimeoutException:
            print("Helpy Chat 메인 페이지 로드 실패: 요소 미확인")

    def get_all_histories(self):
        try:
            self.wait.until(EC.presence_of_all_elements_located(self.CHAT_HISTORY))
            histories = self.driver.find_elements(*self.CHAT_HISTORY)
            print(f"현재 표시된 실제 히스토리 개수: {len(histories)}")
            return histories
        except TimeoutException:
            print("[ERROR] 히스토리 목록을 찾지 못했습니다.")
            return []

    def click_new_chat(self):
        try:
            new_chat_btn = self.wait.until(EC.element_to_be_clickable(self.NEW_CHAT_BUTTON))
            self.driver.execute_script("arguments[0].click();", new_chat_btn)
            print("새 대화 버튼 클릭 완료")
            time.sleep(2)
        except TimeoutException:
            print("새 대화 버튼을 찾지 못했지만, 메시지 전송으로 히스토리 자동 생성 가능")

    def send_message(self, text: str):
        try:
            chat_input = self.wait.until(EC.element_to_be_clickable(self.CHAT_INPUT))
            chat_input.send_keys(text)
            chat_input.send_keys(Keys.ENTER)
            print(f"메시지 전송 완료: {text}")
            time.sleep(3)
        except TimeoutException:
            print("메시지 입력창을 찾지 못했습니다.")

    def click_ellipsis_on_first_history(self):
        try:
            histories = self.get_all_histories()
            if not histories:
                print("히스토리가 없습니다.")
                return

            first_history = histories[0]

            ActionChains(self.driver).move_to_element(first_history).perform()
            time.sleep(0.5) #5번 중 1번은 세 점 버튼이 아니라 대화내용 클릭해서 대기 추가
            print("첫 번째 히스토리에 마우스오버 완료")

            ellipsis_btn = self.wait.until(
                EC.element_to_be_clickable(self.ELLIPSIS_ICON)
            )
            self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", ellipsis_btn)
            ellipsis_btn.click()
            print("세 점 버튼 클릭 완료")
            time.sleep(1)

        except TimeoutException:
            print("세 점 버튼을 찾지 못했습니다.")

    def rename_first_history(self, new_name: str):
        try:
            self.click_ellipsis_on_first_history()

            rename_menu = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//li[contains(., '이름 변경')]"))
            )
            rename_menu.click()
            print("'이름 변경' 메뉴 클릭 완료")

            name_input = self.wait.until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, "input[name='name']"))
            )

            if platform.system() == "Darwin":  # macOS
                name_input.send_keys(Keys.COMMAND, "a")
            else:  # Windows/Linux
                name_input.send_keys(Keys.CONTROL, "a")
            name_input.send_keys(Keys.DELETE)
            print("기존 이름 전체 삭제 완료")

            name_input.send_keys(new_name)
            print(f"'{new_name}' 입력 완료")

            save_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='저장']"))
            )
            
            if new_name.strip() == "":
                if (not save_btn.is_enabled()) or (save_btn.get_attribute("disabled")):
                    print("[INFO] 공백 입력 → 저장 버튼 비활성화 정상 동작")
                else:
                    print("[WARN] 저장 버튼이 여전히 활성화되어 있음")
                return
    
            self.driver.execute_script("arguments[0].scrollIntoView(true);", save_btn)
            save_btn.click()
            print("저장 버튼 클릭 완료")

            time.sleep(2)

        except TimeoutException:
            print("공백 입력 후 저장 버튼이 사라짐 → 정상 동작으로 간주")

    def click_search_sidebar(self):
        try:
            search_button = self.wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//div[@role='button']//span[contains(text(), '검색')]")
                )
            )
            self.driver.execute_script("arguments[0].scrollIntoView(true);", search_button)
            time.sleep(0.5)
            self.driver.execute_script("arguments[0].click();", search_button)
            print("[STEP] 좌측 사이드바의 '검색' 버튼 클릭 완료")

            WebDriverWait(self.driver, 8).until(
                EC.visibility_of_element_located(
                    (By.XPATH, "//input[contains(@placeholder, '대화 검색')]")
                )
            )
            print("[PASS] 검색 모달창 표시 확인")

        except TimeoutException:
            print("[ERROR] '검색' 버튼 클릭 또는 모달 표시 실패")
            raise
        
    from selenium.webdriver.common.keys import Keys

    def clear_search_input(self, element):
        driver = self.driver
        try:
            #기본 clear() 수행
            element.clear()
            time.sleep(0.3)
            print("[INFO] clear() 실행 완료")

            # React 상태 갱신을 위한 input/change 이벤트 강제 트리거
            driver.execute_script("""
                const el = arguments[0];
                const nativeInputValueSetter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, "value").set;
                nativeInputValueSetter.call(el, "");  // 진짜 사용자 입력처럼 value 세팅
                el.dispatchEvent(new Event('input', { bubbles: true }));
                el.dispatchEvent(new Event('change', { bubbles: true }));
            """, element)

            print("[INFO] input/change 이벤트 트리거 완료")
            time.sleep(1)

            #커서 focus 강제 유지 (UI가 다시 렌더링되도록)
            driver.execute_script("arguments[0].focus();", element)
            print("[INFO] focus 복원 완료")

        except Exception as e:
            print(f"[ERROR] clear_search_input 실패: {e}")