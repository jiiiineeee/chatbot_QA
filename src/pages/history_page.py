import platform
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from src.pages.base_page import BasePage
from src.utils.helpers import login


class ChatHistoryPage(BasePage):

    URL = "https://qatrack.elice.io/ai-helpy-chat"

    CHAT_INPUT    = (By.CSS_SELECTOR, "textarea[placeholder*='메시지']")
    WELCOME_TEXT  = (By.XPATH, "//*[contains(text(), '헬피는 똑똑하고 친절한')]")
    CHAT_HISTORY  = (By.CSS_SELECTOR, "a[data-index]")
    TITLE_INPUT   = (By.CSS_SELECTOR, "input[name='name']")
    SAVE_BUTTON   = (By.XPATH, "//button[normalize-space()='저장']")

    SEARCH_BUTTON = (By.XPATH, "//div[@role='button']//span[contains(text(), '검색')]")
    SEARCH_INPUT  = (By.XPATH, "//input[contains(@placeholder, '대화 검색')]")

    def __init__(self, driver):
        super().__init__(driver)
        self.actions = ActionChains(driver)

    # 메인 화면 띄우기
    def load(self):
        self.load_url(self.URL, "헬피챗 메인")
        login(self.driver)

        # CHAT_INPUT 또는 WELCOME 둘 중 하나 뜰 때까지
        try:
            self.wait.until(
                EC.any_of(
                    EC.visibility_of_element_located(self.CHAT_INPUT),
                    EC.visibility_of_element_located(self.WELCOME_TEXT)
                )
            )
        except Exception as e:
            self.handle_exception(e, "메인 화면 로딩")

    # 메시지 보내기
    def send_message(self, text: str):
        try:
            input_el = self.wait_visible(self.CHAT_INPUT, "입력창 표시")
            input_el.send_keys(text)
            input_el.send_keys(Keys.ENTER)
        except Exception as e:
            self.handle_exception(e, f"메시지 전송: {text}")

    # 히스토리 전체 읽기
    def get_all_histories(self):
        try:
            WebDriverWait(self.driver, 5).until(
                EC.presence_of_element_located(self.CHAT_HISTORY)
            )
        except Exception:
            return []
        return self.driver.find_elements(*self.CHAT_HISTORY)

    # 특정 텍스트가 히스토리에 등장할 때까지 기다리는 핵심 함수 ★
    def wait_for_history_with_text(self, text, timeout=10):
        def _check(_):
            try:
                histories = self.get_all_histories()
                for h in histories:
                    try:
                        if text in h.text:
                            return True
                    except Exception:
                        # stale 발생 시 그냥 넘기고 다시 시도
                        continue
                return False
            except Exception:
                return False

        try:
            WebDriverWait(self.driver, timeout, poll_frequency=0.3).until(_check)
        except Exception as e:
            self.handle_exception(e, f"히스토리에 '{text}' 등장 대기")

    # 히스토리 Ellipsis (메뉴) 클릭
    def click_ellipsis_on_first_history(self):
        histories = self.get_all_histories()
        if not histories:
            raise Exception("히스토리가 없습니다.")

        first = histories[0]

        # hover
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            first
        )
        self.actions.move_to_element(first).perform()

        # 메뉴 버튼
        try:
            menu_btn = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "div.menu-button button"))
            )
            self.driver.execute_script("arguments[0].click();", menu_btn)
        except Exception as e:
            self.handle_exception(e, "첫 히스토리 메뉴 버튼 클릭")

    # 이름 변경
    def rename_first_history(self, new_name: str):
        try:
            self.click_ellipsis_on_first_history()

            rename_menu = self.wait_visible(
                (By.XPATH, "//li[contains(., '이름 변경')]"),
                "이름 변경 버튼 표시"
            )
            rename_menu.click()

            name_input = self.wait_visible(self.TITLE_INPUT, "이름 입력창 표시")

            # 전체 선택 후 삭제
            if platform.system() == "Darwin":
                name_input.send_keys(Keys.COMMAND, "a")
            else:
                name_input.send_keys(Keys.CONTROL, "a")

            name_input.send_keys(Keys.DELETE)
            name_input.send_keys(new_name)

            # 빈 문자열 → 저장버튼 비활성화 → 종료
            if new_name.strip() == "":
                return

            save_btn = self.wait_visible(self.SAVE_BUTTON, "저장 버튼 표시")
            self.driver.execute_script("arguments[0].click();", save_btn)

            WebDriverWait(self.driver, 10).until(
                EC.invisibility_of_element_located(self.TITLE_INPUT)
            )

        except Exception as e:
            self.handle_exception(e, f"히스토리 이름 변경: {new_name}")

    # 검색 열기
    def click_search_sidebar(self):
        try:
            self.js_click(self.SEARCH_BUTTON, "검색 사이드바 버튼")
            self.wait_visible(self.SEARCH_INPUT, "검색 입력창 표시")
        except Exception as e:
            self.handle_exception(e, "검색 사이드바 열기")

    # 검색창 초기화
    def clear_search_input(self, element):
        try:
            element.clear()

            # React 제어 input → JS로 value 초기화
            self.driver.execute_script("""
                const el = arguments[0];
                const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, "value").set;
                setter.call(el, "");
                el.dispatchEvent(new Event('input', { bubbles: true }));
                el.dispatchEvent(new Event('change', { bubbles: true }));
            """, element)

            WebDriverWait(self.driver, 5).until(
                lambda d: element.get_attribute("value") == ""
            )
        except Exception as e:
            self.handle_exception(e, "검색 입력 초기화")
