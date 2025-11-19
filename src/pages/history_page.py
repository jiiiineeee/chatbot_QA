import platform

from selenium.common.exceptions import (TimeoutException,NoSuchElementException)
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from src.utils.helpers import login


class ChatHistoryPage:
    URL = "https://qatrack.elice.io/ai-helpy-chat"

    CHAT_INPUT = (By.CSS_SELECTOR, "textarea[placeholder*='메시지']")
    WELCOME_TEXT = (By.XPATH, "//*[contains(text(), '헬피는 똑똑하고 친절한')]")
    CHAT_HISTORY = (By.CSS_SELECTOR, "a[data-index]")
    NEW_CHAT_BUTTON = (By.XPATH, "//span[contains(text(),'새 대화')]/ancestor::a")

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
        except TimeoutException:
            raise TimeoutException("Helpy Chat 메인 페이지 로드 실패")

    def wait_visible(self, locator, timeout=10):
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
        except TimeoutException:
            raise TimeoutException(f"요소가 화면에 나타나지 않음: {locator}")

    def wait_clickable(self, locator, timeout=10):
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
        except TimeoutException:
            raise TimeoutException(f"요소 클릭 불가: {locator}")

    def wait_present(self, locator, timeout=10):
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
        except TimeoutException:
            raise TimeoutException(f"요소 로드 실패: {locator}")

    def get_all_histories(self):
        try:
            self.wait_present(self.CHAT_HISTORY)
            return self.driver.find_elements(*self.CHAT_HISTORY)
        except TimeoutException:
            # 목록 없음은 예외로 처리하지 않음 - 빈 리스트는 정상
            return []

    def click_new_chat(self):
        try:
            btn = self.wait_clickable(self.NEW_CHAT_BUTTON)
            self.driver.execute_script("arguments[0].click();", btn)
        except Exception:
            raise TimeoutException("새 대화 버튼 클릭 실패")

    def send_message(self, text: str):
        try:
            chat_input = self.wait_clickable(self.CHAT_INPUT)
            chat_input.send_keys(text)
            chat_input.send_keys(Keys.ENTER)

            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(
                    (By.XPATH, f"//*[contains(text(), '{text}')]")
                )
            )
        except Exception:
            raise TimeoutException(f"메시지 전송 실패: '{text}'")

    def click_ellipsis_on_first_history(self):
        try:
            histories = self.get_all_histories()
            if not histories:
                raise NoSuchElementException("히스토리가 존재하지 않습니다.")

            first = histories[0]

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});",
                first
            )

            WebDriverWait(self.driver, 10).until(lambda d: first.is_displayed())
            self.actions.move_to_element(first).perform()

            # 히스토리 hover 시 나타나는 메뉴 버튼
            menu_btn = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "div.menu-button button"))
            )
            self.driver.execute_script("arguments[0].click();", menu_btn)

        except TimeoutException:
            raise TimeoutException("첫 번째 히스토리의 메뉴 버튼 클릭 실패")
        except NoSuchElementException:
            raise NoSuchElementException("첫 번째 히스토리를 찾을 수 없습니다.")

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

            # 공백이면 저장 버튼 활성화 X → 그냥 종료
            if new_name.strip() == "":
                return

            save_btn = self.wait_clickable(self.SAVE_BUTTON)
            self.driver.execute_script("arguments[0].scrollIntoView(true);", save_btn)
            save_btn.click()

            WebDriverWait(self.driver, 10).until(
                EC.invisibility_of_element_located(self.TITLE_INPUT)
            )

        except TimeoutException:
            raise TimeoutException(f"히스토리 이름 변경 실패: '{new_name}'")

    def click_search_sidebar(self):
        try:
            btn = self.wait_clickable(self.SEARCH_BUTTON)
            self.driver.execute_script("arguments[0].click();", btn)
            self.wait_visible(self.SEARCH_INPUT)
        except Exception:
            raise TimeoutException("검색 사이드바 열기 실패")

    def clear_search_input(self, element):
        try:
            element.clear()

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

        except Exception:
            raise TimeoutException("검색 입력창 초기화 실패")
