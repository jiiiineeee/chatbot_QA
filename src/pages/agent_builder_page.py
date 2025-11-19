import time
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, ElementNotInteractableException


class AgentBuilderPage:
    DRAFT_BADGE = (By.XPATH, "//span[contains(@class, 'MuiChip-labelSmall')]")

    CHAT_TAB = (By.CSS_SELECTOR, "button[value='chat']")
    SETTINGS_TAB = (By.CSS_SELECTOR, "button[value='form']")
    SETTINGS_TAB_SELECTED = (By.CSS_SELECTOR, "button[value='form'][aria-pressed='true']")

    CREATE_BUTTON = (By.XPATH, "//button[contains(@class, 'MuiButton-containedPrimary')]")
    UPDATE_BUTTON = (By.XPATH, "//button[text()='업데이트']")
    MODAL_CONTAINER = (By.CSS_SELECTOR, "div.MuiDialog-container")

    IMAGE_PLUS_BUTTON = (By.CSS_SELECTOR, "button[class*='css-807ylu'] svg[data-testid='plusIcon']")
    IMAGE_UPLOAD_MENU_ITEM = (By.XPATH, "//li[text()='사진 업로드']")
    IMAGE_INPUT = (By.CSS_SELECTOR, "input[type='file'][accept='image/*']")
    UPLOADED_IMAGE_IMG = (By.CSS_SELECTOR, "img.MuiAvatar-img")

    NAME_INPUT = (By.XPATH, "//input[@name='name']")
    DESCRIPTION_INPUT = (By.XPATH, "//input[@name='description']")
    RULES_TEXTAREA = (By.XPATH, "//textarea[@name='systemPrompt']")
    STARTER_INPUT_0 = (By.XPATH, "//input[@name='conversationStarters.0.value']")

    STARTER_INPUTS_ALL = (By.XPATH, "//input[starts-with(@name, 'conversationStarters')]")
    STARTER_DELETE_BUTTON = (By.XPATH, ".//button[.//svg[@data-testid='xmarkIcon']]")
    KNOWLEDGE_FILE = (By.XPATH, "//input[@type='file']/ancestor::div[contains(@class, 'MuiFormControl-root')]//p[1]")
    KNOWLEDGE_FILE_INPUT = (By.XPATH, "//label[contains(., '파일 업로드')]/input[@type='file']")

    FEATURES_FIELDSET = (By.XPATH, "//fieldset[.//input[@name='toolIds']]")
    WEB_SEARCH_TOGGLE = (By.CSS_SELECTOR, "input[name='toolIds'][value='web_search']")
    WEB_BROWSING_TOGGLE = (By.CSS_SELECTOR, "input[name='toolIds'][value='web_browsing']")
    IMAGE_GENERATION_TOGGLE = (By.CSS_SELECTOR, "input[name='toolIds'][value='image_generation']")
    CODE_EXECUTION_TOGGLE = (By.CSS_SELECTOR, "input[name='toolIds'][value='code_execution']")

    MODAL_TITLE = (By.XPATH, "//h2[text()='공개 설정']")
    MODAL_SAVE_BUTTON = (By.CSS_SELECTOR, "button[form='publish-setting-form']")
    MODAL_CANCEL_BUTTON = (By.XPATH, "//div[contains(@class, 'MuiDialogActions-root')]//button[text()='취소']")

    PREVIEW_NAME = (By.XPATH, "//div[contains(@class, 'MuiAvatar-root')]/following-sibling::div//h6")
    PREVIEW_DESCRIPTION = (
    By.XPATH, "//div[contains(@class, 'MuiAvatar-root')]/following-sibling::div//h6/following-sibling::div/p")
    PREVIEW_STARTERS_ALL = (By.XPATH, "//div[contains(@class, 'MuiPaper-root') and @type='button']//p")

    CHAT_TAB_WELCOME_MESSAGE = (By.XPATH, "//div[contains(@class, 'eglo0y10')]//div[@data-status='complete']/p[1]")
    CHAT_TAB_INPUT = (By.XPATH, "//form[contains(@class, 'e1826rbt1')]//textarea[@name='input']")

    PREVIEW_TITLE_TEXT = (By.CSS_SELECTOR, "div.css-16ypwk4 p.css-hfhr95")
    PREVIEW_CHAT_INPUT = (By.XPATH, "//div[contains(@class, 'ekpvx900')]//form//textarea[@name='input']")

    def __init__(self, driver):
        self.driver = driver
        self.wait_10s = WebDriverWait(self.driver, 10)
        self.wait_1s = WebDriverWait(self.driver, 1)

    def _scroll_to_and_check_visibility(self, locator):
        try:
            element = self.wait_10s.until(EC.presence_of_element_located(locator))
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            self.wait_1s.until(EC.visibility_of(element))
            return True
        except TimeoutException:
            raise TimeoutException(f"요소를 찾거나 화면에 표시할 수 없습니다: {locator}")

    def is_draft_badge_displayed(self):
        return self._scroll_to_and_check_visibility(self.DRAFT_BADGE)

    def is_chat_tab_displayed(self):
        return self._scroll_to_and_check_visibility(self.CHAT_TAB)

    def is_settings_tab_displayed(self):
        return self._scroll_to_and_check_visibility(self.SETTINGS_TAB)

    def is_settings_tab_selected(self):
        try:
            self.wait_10s.until(EC.presence_of_element_located(self.SETTINGS_TAB_SELECTED))
            return True
        except TimeoutException:
            raise TimeoutException("Settings 탭이 선택된 상태가 아닙니다.")

    def wait_for_form_to_load(self):
        try:
            self.wait_10s.until(EC.visibility_of_element_located(self.SETTINGS_TAB))
        except TimeoutException:
            raise Exception("AgentBuilderPage의 Settings 폼이 로드되지 않았습니다.")

    def is_image_button_displayed(self):
        return self._scroll_to_and_check_visibility(self.IMAGE_PLUS_BUTTON)

    def is_name_input_displayed(self):
        return self._scroll_to_and_check_visibility(self.NAME_INPUT)

    def is_description_input_displayed(self):
        return self._scroll_to_and_check_visibility(self.DESCRIPTION_INPUT)

    def is_rules_textarea_displayed(self):
        return self._scroll_to_and_check_visibility(self.RULES_TEXTAREA)

    def is_starter_input_displayed(self):
        return self._scroll_to_and_check_visibility(self.STARTER_INPUT_0)

    def is_features_fieldset_displayed(self):
        return self._scroll_to_and_check_visibility(self.FEATURES_FIELDSET)

    def is_update_button_displayed(self):
        try:
            return self.wait_10s.until(EC.visibility_of_element_located(self.UPDATE_BUTTON)).is_displayed()
        except TimeoutException:
            raise TimeoutException("Update 버튼이 표시되지 않았습니다.")

    def _click_toggle_by_locator(self, locator):
        try:
            input_element = self.wait_10s.until(EC.presence_of_element_located(locator))
            element_to_click = input_element.find_element(By.XPATH, "./..")
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element_to_click)
            self.wait_1s.until(EC.visibility_of(element_to_click))
            element_to_click.click()
        except TimeoutException:
            raise Exception(f"토글(span)을 찾을 수 없습니다: {locator}")
        except ElementNotInteractableException:
            raise Exception(f"토글(span)이 'not interactable'입니다: {locator}")

    def _is_toggle_selected(self, locator):
        try:
            element = self.wait_10s.until(EC.presence_of_element_located(locator))
            return element.is_selected()
        except TimeoutException:
            raise TimeoutException(f"토글({locator})을 찾을 수 없어 선택 상태를 확인할 수 없습니다.")

    def click_web_search_toggle(self):
        self._click_toggle_by_locator(self.WEB_SEARCH_TOGGLE)

    def is_web_search_toggle_selected(self):
        return self._is_toggle_selected(self.WEB_SEARCH_TOGGLE)

    def click_web_browsing_toggle(self):
        self._click_toggle_by_locator(self.WEB_BROWSING_TOGGLE)

    def is_web_browsing_toggle_selected(self):
        return self._is_toggle_selected(self.WEB_BROWSING_TOGGLE)

    def click_image_generation_toggle(self):
        self._click_toggle_by_locator(self.IMAGE_GENERATION_TOGGLE)

    def is_image_generation_toggle_selected(self):
        return self._is_toggle_selected(self.IMAGE_GENERATION_TOGGLE)

    def click_code_execution_toggle(self):
        self._click_toggle_by_locator(self.CODE_EXECUTION_TOGGLE)

    def is_code_execution_toggle_selected(self):
        return self._is_toggle_selected(self.CODE_EXECUTION_TOGGLE)

    def enter_name(self, name_text):
        try:
            element = self.wait_10s.until(EC.visibility_of_element_located(self.NAME_INPUT))
            element.clear()
            element.send_keys(name_text)
        except TimeoutException:
            raise Exception("Name 입력 필드를 찾을 수 없습니다.")

    def enter_description(self, desc_text):
        try:
            if self._scroll_to_and_check_visibility(self.DESCRIPTION_INPUT):
                element = self.wait_10s.until(EC.visibility_of_element_located(self.DESCRIPTION_INPUT))
                element.clear()
                element.send_keys(desc_text)
            else:
                raise TimeoutException
        except TimeoutException:
            raise Exception("Description 입력 필드를 찾을 수 없습니다.")

    def enter_rules(self, rules_text):
        try:
            if self._scroll_to_and_check_visibility(self.RULES_TEXTAREA):
                element = self.wait_10s.until(EC.visibility_of_element_located(self.RULES_TEXTAREA))
                element.clear()
                element.send_keys(rules_text)
            else:
                raise TimeoutException
        except TimeoutException:
            raise Exception("Rules 입력 필드를 찾을 수 없습니다.")

    def is_create_button_enabled(self):
        try:
            element = self.wait_10s.until(EC.presence_of_element_located(self.CREATE_BUTTON))
            return element.is_enabled()
        except TimeoutException:
            raise TimeoutException("'만들기' 버튼을 찾을 수 없어 활성화 상태를 확인할 수 없습니다.")

    def is_update_button_disabled(self):
        try:
            button = self.wait_10s.until(
                EC.presence_of_element_located(self.UPDATE_BUTTON)
            )
            return button.get_attribute("disabled") is not None
        except TimeoutException:
            raise Exception("'Update' 버튼을 찾지 못했습니다.")

    def click_create_button(self):
        try:
            element = self.wait_10s.until(EC.element_to_be_clickable(self.CREATE_BUTTON))
            element.click()
        except TimeoutException:
            raise Exception("Create 버튼을 찾을 수 없거나 클릭할 수 없습니다.")

    def is_public_settings_modal_displayed(self):
        try:
            self.wait_10s.until(EC.visibility_of_element_located(self.MODAL_TITLE))
            return True
        except TimeoutException:
            raise TimeoutException("'공개 설정' 모달이 표시되지 않았습니다.")

    def trigger_blur(self):
        try:
            self.wait_10s.until(EC.element_to_be_clickable(self.DRAFT_BADGE)).click()
        except TimeoutException:
            raise Exception("포커스를 해제(blur)하기 위해 'Draft' 배지를 클릭할 수 없습니다.")

    def wait_for_create_button_to_be_enabled(self):
        try:
            self.wait_10s.until(
                EC.element_to_be_clickable(self.CREATE_BUTTON)
            )
            return True
        except TimeoutException:
            raise TimeoutException("'만들기' 버튼이 활성화되기를 기다렸지만 타임아웃되었습니다.")

    def click_modal_cancel_button(self):
        try:
            element = self.wait_10s.until(
                EC.element_to_be_clickable(self.MODAL_CANCEL_BUTTON)
            )
            element.click()
        except TimeoutException:
            raise Exception("'Public settings' 모달의 '취소' 버튼을 찾을 수 없거나 클릭할 수 없습니다.")

    def click_modal_save_button(self):
        try:
            element = self.wait_10s.until(
                EC.element_to_be_clickable(self.MODAL_SAVE_BUTTON)
            )
            element.click()
        except TimeoutException:
            raise Exception("'Public settings' 모달의 '저장' 버튼을 찾을 수 없거나 클릭할 수 없습니다.")

    def wait_for_modal_to_disappear(self):
        try:
            self.wait_10s.until(
                EC.invisibility_of_element_located(self.MODAL_CONTAINER)
            )
            return True
        except TimeoutException:
            raise TimeoutException("모달이 사라지지 않았습니다.")

    def get_starter_input_element_by_index(self, index):
        try:
            locator = (By.NAME, f"conversationStarters.{index}.value")
            if self._scroll_to_and_check_visibility(locator):
                return self.wait_10s.until(EC.visibility_of_element_located(locator))
            else:
                raise TimeoutException
        except TimeoutException:
            raise TimeoutException(f"시작 대화 입력창(index: {index})을 찾을 수 없습니다.")

    def enter_conversation_starter(self, index, text_to_enter):
        try:
            element = self.get_starter_input_element_by_index(index)
            if element:
                element.clear()
                element.send_keys(text_to_enter)
            else:
                raise TimeoutException
        except TimeoutException:
            raise Exception(f"'conversationStarters.{index}.value' 입력창을 찾을 수 없습니다.")

    def click_delete_starter_button(self, index):
        try:
            # 특정 input 필드를 기준으로, 그 바로 다음에 오는 형제(div)의 자식(button)을 찾는 직접적인 XPath
            button_locator = (
                By.XPATH,
                f"//input[@name='conversationStarters.{index}.value']/following-sibling::div/button"
            )

            # 위에서 정의한 로케이터로 삭제 버튼을 직접 찾습니다.
            delete_button = self.wait_10s.until(
                EC.presence_of_element_located(button_locator)
            )

            # 찾은 버튼을 클릭합니다.
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", delete_button)
            self.wait_1s.until(EC.element_to_be_clickable(delete_button)).click()

        except TimeoutException:
            raise Exception(f"'conversationStarters.{index}.value' 항목의 삭제 버튼을 찾거나 클릭할 수 없습니다.")
        except NoSuchElementException:
            raise Exception(f"'conversationStarters.{index}.value' (index {index}) 항목의 삭제 버튼을 찾지 못했습니다.")

    def is_starter_input_present(self, index):
        try:
            locator = (By.NAME, f"conversationStarters.{index}.value")
            self.wait_1s.until(EC.presence_of_element_located(locator))
            return True
        except TimeoutException:
            raise TimeoutException(f"시작 대화 입력창(index: {index})이 존재하지 않습니다.")

    def wait_for_starter_count_to_be(self, expected_count):
        try:
            self.wait_10s.until(
                lambda d: len(d.find_elements(*self.STARTER_INPUTS_ALL)) == expected_count
            )
            return True
        except TimeoutException:
            raise TimeoutException(f"시작 대화 입력창의 개수가 {expected_count}개가 되기를 기다렸지만 타임아웃되었습니다.")

    def upload_profile_image(self, file_path):
        try:
            self.wait_10s.until(EC.element_to_be_clickable(self.IMAGE_PLUS_BUTTON)).click()
            self.wait_10s.until(EC.element_to_be_clickable(self.IMAGE_UPLOAD_MENU_ITEM)).click()

            file_input = self.wait_10s.until(
                EC.presence_of_element_located(self.IMAGE_INPUT)
            )
            file_input.send_keys(file_path)
        except TimeoutException:
            raise Exception("프로필 이미지 '+' 버튼, '사진 업로드' 메뉴, 또는 file input을 찾을 수 없습니다.")

    def is_profile_image_uploaded(self):
        try:
            element = self.wait_10s.until(
                EC.visibility_of_element_located(self.UPLOADED_IMAGE_IMG)
            )
            src_attribute = element.get_attribute("src")
            return src_attribute and "blob.core.windows.net" in src_attribute
        except TimeoutException:
            raise TimeoutException("업로드된 프로필 이미지가 표시되지 않았습니다.")

    def upload_knowledge_file(self, file_path):
        try:
            file_input = self.wait_10s.until(
                EC.presence_of_element_located(self.KNOWLEDGE_FILE_INPUT)
            )
            file_input.send_keys(file_path)
        except TimeoutException:
            raise Exception("'지식' 섹션의 '파일 업로드' input을 찾을 수 없습니다.")

    def is_knowledge_file_uploaded(self, filename):
        try:
            upload_success_locator = (
                By.XPATH,
                f"//div[contains(@class, 'css-16tg48q')][normalize-space(.//p)='{filename}' and contains(.//span, '성공')]"
            )

            self.wait_10s.until(
                EC.visibility_of_element_located(upload_success_locator)
            )
            return True
        except TimeoutException:
            self.driver.save_screenshot(f"upload_failure_{filename}.png")
            raise TimeoutException(f"지식 파일 '{filename}'의 업로드 성공 상태가 표시되지 않았습니다.")

    def get_conversation_starter_element(self, index):
        try:
            locator = (By.NAME, f"conversationStarters.{index}.value")
            if self._scroll_to_and_check_visibility(locator):
                return self.wait_10s.until(EC.visibility_of_element_located(locator))
            else:
                raise TimeoutException
        except TimeoutException:
            raise TimeoutException(f"시작 대화 입력창(index: {index})을 찾을 수 없습니다.")

    def get_preview_name(self):
        try:
            element = self.wait_10s.until(
                EC.visibility_of_element_located(self.PREVIEW_NAME)
            )
            return element.text
        except TimeoutException:
            raise TimeoutException("미리보기에서 에이전트 이름을 찾을 수 없습니다.")

    def get_preview_description(self):
        try:
            element = self.wait_10s.until(
                EC.visibility_of_element_located(self.PREVIEW_DESCRIPTION)
            )
            return element.text
        except TimeoutException:
            raise TimeoutException("미리보기에서 에이전트 설명을 찾을 수 없습니다.")

    def is_preview_starter_displayed(self, starter_text):
        try:
            locator = (
            By.XPATH, f"//div[contains(@class, 'MuiPaper-root') and @type='button']//p[text()='{starter_text}']")
            self.wait_10s.until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            raise TimeoutException(f"미리보기에서 시작 대화 '{starter_text}'가 표시되지 않았습니다.")

    def get_chat_tab_text(self):
        try:
            element = self.wait_10s.until(EC.visibility_of_element_located(self.CHAT_TAB))
            return element.text
        except TimeoutException:
            raise TimeoutException("Chat 탭의 텍스트를 찾을 수 없습니다.")

    def get_settings_tab_text(self):
        try:
            element = self.wait_10s.until(EC.visibility_of_element_located(self.SETTINGS_TAB))
            return element.text
        except TimeoutException:
            raise TimeoutException("Settings 탭의 텍스트를 찾을 수 없습니다.")

    def _get_label_text(self, input_name):
        try:
            locator = (
            By.XPATH, f"//input[@name='{input_name}']/ancestor::div[contains(@class, 'MuiFormControl-root')]//label")
            element = self.wait_10s.until(EC.presence_of_element_located(locator))
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            self.wait_1s.until(EC.visibility_of(element))
            return element.text
        except TimeoutException:
            raise TimeoutException(f"'{input_name}' 입력 필드의 레이블을 찾을 수 없습니다.")

    def _get_placeholder_text(self, locator):
        try:
            element = self.wait_10s.until(EC.presence_of_element_located(locator))
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            self.wait_1s.until(EC.visibility_of(element))
            return element.get_attribute("placeholder")
        except TimeoutException:
            raise TimeoutException(f"플레이스홀더를 찾을 수 없습니다: {locator}")

    def get_name_label_text(self):
        return self._get_label_text("name")

    def get_name_placeholder_text(self):
        return self._get_placeholder_text(self.NAME_INPUT)

    def get_description_label_text(self):
        return self._get_label_text("description")

    def get_description_placeholder_text(self):
        return self._get_placeholder_text(self.DESCRIPTION_INPUT)

    def get_rules_label_text(self):
        try:
            locator = (
            By.XPATH, f"//textarea[@name='systemPrompt']/ancestor::div[contains(@class, 'MuiFormControl-root')]//label")
            element = self.wait_10s.until(EC.presence_of_element_located(locator))
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            self.wait_1s.until(EC.visibility_of(element))
            return element.text
        except TimeoutException:
            raise TimeoutException("'Rules' 입력 필드의 레이블을 찾을 수 없습니다.")

    def get_rules_placeholder_text(self):
        try:
            locator = (By.NAME, "systemPrompt")
            element = self.wait_10s.until(EC.presence_of_element_located(locator))
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            self.wait_1s.until(EC.visibility_of(element))
            return element.get_attribute("placeholder")
        except TimeoutException:
            raise TimeoutException("'Rules' 입력 필드의 플레이스홀더를 찾을 수 없습니다.")

    def get_starter_label_text(self):
        return self._get_label_text("conversationStarters.0.value")

    def get_starter_placeholder_text(self):
        return self._get_placeholder_text(self.STARTER_INPUT_0)

    def get_knowledge_title_text(self):
        try:
            element = self.wait_10s.until(EC.presence_of_element_located(self.KNOWLEDGE_TITLE))
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            self.wait_1s.until(EC.visibility_of(element))
            return element.text
        except TimeoutException:
            raise TimeoutException("'Knowledge' 섹션의 제목을 찾을 수 없습니다.")

    def get_features_title_text(self):
        try:
            element = self.wait_10s.until(EC.presence_of_element_located(self.FEATURES_FIELDSET))
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            self.wait_1s.until(EC.visibility_of(element))
            legend = element.find_element(By.TAG_NAME, "legend")
            return legend.text
        except TimeoutException:
            raise TimeoutException("'Features' 섹션의 제목을 찾을 수 없습니다.")

    def get_create_button_text(self):
        try:
            element = self.wait_10s.until(EC.presence_of_element_located(self.CREATE_BUTTON))
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            self.wait_1s.until(EC.visibility_of(element))
            return element.text
        except TimeoutException:
            raise TimeoutException("'만들기' 버튼의 텍스트를 찾을 수 없습니다.")

    def get_name_input_value(self):
        try:
            element = self.wait_10s.until(
                EC.visibility_of_element_located(self.NAME_INPUT)
            )
            return element.get_attribute("value")
        except TimeoutException:
            raise Exception("Name 입력 필드를 찾을 수 없어 값을 가져올 수 없습니다.")

    def get_preview_name(self):
        try:
            element = self.wait_10s.until(
                EC.visibility_of_element_located(self.PREVIEW_NAME)
            )
            return element.text
        except TimeoutException:
            raise TimeoutException("미리보기에서 에이전트 이름을 찾을 수 없습니다.")

    def get_preview_description(self):
        try:
            element = self.wait_10s.until(
                EC.visibility_of_element_located(self.PREVIEW_DESCRIPTION)
            )
            return element.text
        except TimeoutException:
            raise TimeoutException("미리보기에서 에이전트 설명을 찾을 수 없습니다.")

    def _get_toggle_label_text_by_value(self, value_name):
        try:
            locator = (By.XPATH,
                       f"//label[.//input[@name='toolIds' and @value='{value_name}']]//span[contains(@class, 'MuiFormControlLabel-label')]")
            element = self.wait_10s.until(EC.visibility_of_element_located(locator))
            return element.text
        except TimeoutException:
            raise TimeoutException(f"'{value_name}' 토글의 레이블 텍스트를 찾을 수 없습니다.")

    def get_web_search_label_text(self):
        return self._get_toggle_label_text_by_value("web_search")

    def get_web_browsing_label_text(self):
        return self._get_toggle_label_text_by_value("web_browsing")

    def get_image_generation_label_text(self):
        return self._get_toggle_label_text_by_value("image_generation")

    def get_code_execution_label_text(self):
        return self._get_toggle_label_text_by_value("code_execution")

    def click_chat_tab(self):
        try:
            self.wait_10s.until(EC.element_to_be_clickable(self.CHAT_TAB)).click()
            # 탭 클릭 후 챗 UI가 로드될 때까지 대기 (입력창 기준)
            self.wait_10s.until(EC.visibility_of_element_located(self.CHAT_TAB_INPUT))
        except TimeoutException:
            raise Exception("'Create with chat' 탭을 클릭하거나 로드할 수 없습니다.")

    def get_chat_welcome_message(self):
        try:
            element = self.wait_10s.until(EC.visibility_of_element_located(self.CHAT_TAB_WELCOME_MESSAGE))
            return element.text
        except TimeoutException:
            raise TimeoutException("채팅 탭의 환영 메시지를 찾을 수 없습니다.")

    def get_chat_placeholder_text(self):
        try:
            element = self.wait_10s.until(EC.visibility_of_element_located(self.CHAT_TAB_INPUT))
            return element.get_attribute("placeholder")
        except TimeoutException:
            raise TimeoutException("채팅 탭의 입력창 플레이스홀더를 찾을 수 없습니다.")

    def get_preview_title_text(self):
        try:
            element = self.wait_10s.until(
                EC.visibility_of_element_located(self.PREVIEW_TITLE_TEXT)
            )
            return element.text
        except TimeoutException:
            raise TimeoutException("미리보기의 제목 텍스트를 찾을 수 없습니다.")

    def get_preview_placeholder_text(self):
        try:
            element = self.wait_10s.until(
                EC.visibility_of_element_located(self.PREVIEW_CHAT_INPUT)
            )
            return element.get_attribute("placeholder")
        except TimeoutException:
            raise TimeoutException("미리보기의 채팅 입력창 플레이스홀더를 찾을 수 없습니다.")
