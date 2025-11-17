import platform

from selenium.common.exceptions import TimeoutException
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
        except TimeoutException:
            raise Exception("Helpy Chat 메인 페이지 로드 실패")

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
            return self.driver.find_elements(*self.CHAT_HISTORY)
        except TimeoutException:
            return []

    def wait_history_with_text(self, text: str, timeout: int = 10):
        WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(
                (By.XPATH, f"//*[contains(text(), '{text}')]")
            )
        )

    def click_new_chat(self):
        try:
            btn = self.wait_clickable(self.NEW_CHAT_BUTTON)
            self.driver.execute_script("arguments[0].click();", btn)
        except Exception:
            pass

    def send_message(self, text: str):
        try:
            chat_input = self.wait_clickable(self.CHAT_INPUT)
            chat_input.send_keys(text)
            chat_input.send_keys(Keys.ENTER)
            self.wait_history_with_text(text)
        except TimeoutException:
            raise Exception("메시지 입력창 확인 실패")

    def click_ellipsis_on_first_history(self):
        try:
            histories = self.get_all_histories()
            if not histories:
                return False

            first = histories[0]
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});", first
            )

            WebDriverWait(self.driver, 10).until(lambda d: first.is_displayed())
            self.actions.move_to_element(first).perform()

            menu_button = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, "div.menu-button button")
                )
            )

            self.driver.execute_script("arguments[0].click();", menu_button)
            return True

        except:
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

            save_btn = self.wait_present(self.SAVE_BUTTON)

            if new_name.strip() == "":
                return

            save_btn = self.wait_clickable(self.SAVE_BUTTON)
            self.driver.execute_script("arguments[0].scrollIntoView(true);", save_btn)
            save_btn.click()

            WebDriverWait(self.driver, 10).until(
                EC.invisibility_of_element_located(self.TITLE_INPUT)
            )

        except TimeoutException:
            pass

    def click_search_sidebar(self):
        btn = self.wait_clickable(self.SEARCH_BUTTON)
        self.driver.execute_script("arguments[0].click();", btn)
        self.wait_visible(self.SEARCH_INPUT)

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
        except:
            pass
