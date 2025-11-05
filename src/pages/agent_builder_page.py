import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException


class AgentBuilderPage:
    DRAFT_BADGE = (By.XPATH, "//span[text()='초안']")

    CHAT_TAB = (By.XPATH, "//button[@value='chat' and text()='대화로 만들기']")
    SETTINGS_TAB = (By.XPATH, "//button[@value='form' and text()='설정']")
    SETTINGS_TAB_SELECTED = (By.CSS_SELECTOR, "button[value='form'][aria-pressed='true']")

    IMAGE_BUTTON = (By.CSS_SELECTOR, "form button.MuiButtonBase-root[tabindex='0']")
    NAME_INPUT = (By.NAME, "name")
    # DESCRIPTION_INPUT = (By.NAME, "description") 로 못찾는 이슈로 플레이스홀더로 변경
    DESCRIPTION_INPUT = (By.CSS_SELECTOR, "input[placeholder='에이전트의 짧은 설명을 입력해보세요']")
    RULES_TEXTAREA = (By.NAME, "systemPrompt")
    STARTER_INPUT = (By.NAME, "conversationStarters.0.value")

    KNOWLEDGE_FILE_UPLOAD_BUTTON = (By.XPATH, "//label[contains(@class, 'MuiButton-root') and text()='파일 업로드']")

    FEATURES_FIELDSET = (By.XPATH, "//fieldset[legend[text()='기능']]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def _scroll_to_and_check_visibility(self, locator):
        try:
            element = self.wait.until(EC.presence_of_element_located(locator))
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            time.sleep(0.5)
            self.wait.until(EC.visibility_of(element))
            return True
        except TimeoutException:
            return False

    def is_draft_badge_displayed(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.DRAFT_BADGE))
            return True
        except TimeoutException:
            return False

    def is_chat_tab_displayed(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.CHAT_TAB))
            return True
        except TimeoutException:
            return False

    def is_settings_tab_displayed(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.SETTINGS_TAB))
            return True
        except TimeoutException:
            return False

    def is_settings_tab_selected(self):
        try:
            self.wait.until(EC.presence_of_element_located(self.SETTINGS_TAB_SELECTED))
            return True
        except TimeoutException:
            return False

    def wait_for_form_to_load(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.IMAGE_BUTTON))
        except TimeoutException:
            raise Exception("AgentBuilderPage의 Settings 폼(Image Button)이 로드되지 않았습니다.")

    def is_image_button_displayed(self):
        return self._scroll_to_and_check_visibility(self.IMAGE_BUTTON)

    def is_name_input_displayed(self):
        return self._scroll_to_and_check_visibility(self.NAME_INPUT)

    def is_description_input_displayed(self):
        return self._scroll_to_and_check_visibility(self.DESCRIPTION_INPUT)

    def is_rules_textarea_displayed(self):
        return self._scroll_to_and_check_visibility(self.RULES_TEXTAREA)

    def is_starter_input_displayed(self):
        return self._scroll_to_and_check_visibility(self.STARTER_INPUT)

    def is_knowledge_upload_displayed(self):
        return self._scroll_to_and_check_visibility(self.KNOWLEDGE_FILE_UPLOAD_BUTTON)

    def is_features_fieldset_displayed(self):
        return self._scroll_to_and_check_visibility(self.FEATURES_FIELDSET)