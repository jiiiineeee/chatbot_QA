import time
import platform
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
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
    TITLE_INPUT = (By.CSS_SELECTOR, "input[name='name']")
    SAVE_BUTTON = (By.XPATH, "//button[normalize-space()='저장']")

    SEARCH_BUTTON = (By.XPATH, "//div[@role='button']//span[contains(text(), '검색')]")
    SEARCH_INPUT = (By.XPATH, "//input[contains(@placeholder, '대화 검색')]")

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
            print("Helpy Chat 메인 페이지 로드 실패")

    def wait_visible(self, locator):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_clickable(self, locator):
        return WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(locator)
        )

    def wait_present(self, locator):
        return WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(locator)
        )

    def get_all_histories(self):
        try:
            self.wait_present(self.CHAT_HISTORY)
            histories = self.driver.find_elements(*self.CHAT_HISTORY)
            print(f"현재 화면에 표시된 히스토리 수: {len(histories)}")
            return histories
        except TimeoutException:
            print("히스토리가 표시되지 않음")
            return []

    def click_new_chat(self):
        try:
            btn = self.wait_clickable(self.NEW_CHAT_BUTTON)
            self.driver.execute_script("arguments[0].click();", btn)
            time.sleep(1)
        except:
            print("새 대화 버튼 클릭 실패 → 메시지 전송으로 생성 예정")

    def send_message(self, text: str):
        try:
            chat_input = self.wait_clickable(self.CHAT_INPUT)
            chat_input.send_keys(text)
            chat_input.send_keys(Keys.ENTER)
            time.sleep(1)
            print(f"'{text}' 메시지 전송 완료")

        except TimeoutException:
            print("메시지 입력창 확인 실패")

    def click_ellipsis_on_first_history(self):
        try:
            histories = self.get_all_histories()
            if not histories:
                print("히스토리가 없습니다.")
                return False

            first = histories[0]

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});", first
            )
            time.sleep(0.3)
            self.actions.move_to_element(first).perform()
            time.sleep(0.3)

            menu_button = first.find_element(
                By.CSS_SELECTOR,
                "div.menu-button button"
            )

            self.driver.execute_script("arguments[0].click();", menu_button)
            time.sleep(0.5)

            print("세 점 버튼 클릭 성공")
            return True

        except Exception as e:
            print(f"세 점 버튼 클릭 실패: {e}")
            return False


    def rename_first_history(self, new_name: str):
        try:
            self.click_ellipsis_on_first_history()

            rename_menu = self.wait_clickable(
                (By.XPATH, "//li[contains(., '이름 변경')]")
            )
            rename_menu.click()

            name_input = self.wait_visible(self.TITLE_INPUT)

            if platform.system() == "Darwin":
                name_input.send_keys(Keys.COMMAND, "a")
            else:
                name_input.send_keys(Keys.CONTROL, "a")
            name_input.send_keys(Keys.DELETE)

            name_input.send_keys(new_name)
            print(f"'{new_name}' 입력 완료")

            save_btn = self.wait_clickable(self.SAVE_BUTTON)

            if new_name.strip() == "":
                if not save_btn.is_enabled():
                    print("공백 입력 → 저장 비활성화 정상")
                return

            self.driver.execute_script("arguments[0].scrollIntoView(true);", save_btn)
            save_btn.click()
            time.sleep(1)

        except TimeoutException:
            print("공백 입력 후 저장 버튼 사라짐 → 정상 동작 간주")

    def click_search_sidebar(self):
        btn = self.wait_clickable(self.SEARCH_BUTTON)
        self.driver.execute_script("arguments[0].click();", btn)

        self.wait_visible(self.SEARCH_INPUT)
        print("검색창 열림 확인")

    def clear_search_input(self, element):
        try:
            element.clear()
            time.sleep(0.3)

            self.driver.execute_script("""
                const el = arguments[0];
                const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, "value").set;

                setter.call(el, "");
                el.dispatchEvent(new Event('input', { bubbles: true }));
                el.dispatchEvent(new Event('change', { bubbles: true }));
            """, element)

            time.sleep(0.3)
        except Exception as e:
            print(f"clear_search_input 실패: {e}")
