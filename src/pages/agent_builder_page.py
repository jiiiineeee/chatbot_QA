from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage


class AgentBuilderPage(BasePage):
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

    MODAL_TITLE = (By.CSS_SELECTOR, "h2.MuiDialogTitle-root")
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
    SUCCESS_TOAST_MESSAGE = (By.XPATH, "//div[contains(@class, 'notistack-MuiContent-success')]")

    def __init__(self, driver):
        super().__init__(driver)

    def is_draft_badge_displayed(self):
        return self.wait_visible(self.DRAFT_BADGE, "DRAFT 뱃지")

    def is_chat_tab_displayed(self):
        return self.wait_visible(self.CHAT_TAB, "채팅 탭")

    def is_settings_tab_displayed(self):
        return self.wait_visible(self.SETTINGS_TAB, "설정 탭")

    def is_settings_tab_selected(self):
        return self.wait_visible(self.SETTINGS_TAB_SELECTED, "선택된 설정 탭")

    def wait_for_form_to_load(self):
        self.wait_visible(self.SETTINGS_TAB, "설정 탭")

    def is_image_button_displayed(self):
        return self.wait_visible(self.IMAGE_PLUS_BUTTON, "이미지 추가 버튼")

    def is_name_input_displayed(self):
        return self.wait_visible(self.NAME_INPUT, "이름 입력란")

    def is_description_input_displayed(self):
        return self.wait_visible(self.DESCRIPTION_INPUT, "설명 입력란")

    def is_rules_textarea_displayed(self):
        return self.wait_visible(self.RULES_TEXTAREA, "규칙 텍스트 영역")

    def is_starter_input_displayed(self):
        return self.wait_visible(self.STARTER_INPUT_0, "대화 시작 입력란")

    def is_features_fieldset_displayed(self):
        return self.wait_visible(self.FEATURES_FIELDSET, "기능 필드셋")

    def is_update_button_displayed(self):
        return self.wait_visible(self.UPDATE_BUTTON, "업데이트 버튼").is_displayed()

    def _is_toggle_selected(self, locator):
        return self.find(locator, "토글").is_selected()

    def click_web_search_toggle(self):
        self.js_click(self.WEB_SEARCH_TOGGLE, "웹 검색 토글")

    def is_web_search_toggle_selected(self):
        return self._is_toggle_selected(self.WEB_SEARCH_TOGGLE)

    def click_web_browsing_toggle(self):
        self.js_click(self.WEB_BROWSING_TOGGLE, "웹 브라우징 토글")

    def is_web_browsing_toggle_selected(self):
        return self._is_toggle_selected(self.WEB_BROWSING_TOGGLE)

    def click_image_generation_toggle(self):
        self.js_click(self.IMAGE_GENERATION_TOGGLE, "이미지 생성 토글")

    def is_image_generation_toggle_selected(self):
        return self._is_toggle_selected(self.IMAGE_GENERATION_TOGGLE)

    def click_code_execution_toggle(self):
        self.js_click(self.CODE_EXECUTION_TOGGLE, "코드 실행 토글")

    def is_code_execution_toggle_selected(self):
        return self._is_toggle_selected(self.CODE_EXECUTION_TOGGLE)

    def enter_name(self, name_text):
        self.send_keys(self.NAME_INPUT, name_text, "이름 입력")

    def enter_description(self, desc_text):
        self.send_keys(self.DESCRIPTION_INPUT, desc_text, "설명 입력")

    def enter_rules(self, rules_text):
        self.send_keys(self.RULES_TEXTAREA, rules_text, "규칙 입력")

    def is_create_button_enabled(self):
        return self.find(self.CREATE_BUTTON, "만들기 버튼").is_enabled()

    def is_update_button_disabled(self):
        return self.find(self.UPDATE_BUTTON, "업데이트 버튼").get_attribute("disabled") is not None

    def click_create_button(self):
        self.click(self.CREATE_BUTTON, "만들기 버튼")

    def is_public_settings_modal_displayed(self):
        return self.wait_visible(self.MODAL_TITLE, "'공개 설정' 모달")

    def trigger_blur(self):
        self.click(self.DRAFT_BADGE, "포커스 해제를 위한 DRAFT 뱃지 کلิก")

    def wait_for_create_button_to_be_enabled(self):
        self.wait_visible(self.CREATE_BUTTON, "'만들기' 버튼 활성화 대기")

    def click_modal_cancel_button(self):
        self.click(self.MODAL_CANCEL_BUTTON, "모달 취소 버튼")

    def click_modal_save_button(self):
        self.click(self.MODAL_SAVE_BUTTON, "모달 저장 버튼")

    def wait_for_modal_to_disappear(self):
        from selenium.webdriver.support import expected_conditions as EC
        try:
            self.wait.until(
                EC.invisibility_of_element_located(self.MODAL_CONTAINER)
            )
            return True
        except Exception as e:
            self.handle_exception(e, "모달 사라짐 대기")

    def get_starter_input_element_by_index(self, index):
        locator = (By.NAME, f"conversationStarters.{index}.value")
        return self.wait_visible(locator, f"시작 대화 입력창 (인덱스 {index})")

    def enter_conversation_starter(self, index, text_to_enter):
        locator = (By.NAME, f"conversationStarters.{index}.value")
        self.send_keys(locator, text_to_enter, f"시작 대화 입력 (인덱스 {index})")

    def click_delete_starter_button(self, index):
        button_locator = (
            By.XPATH,
            f"//input[@name='conversationStarters.{index}.value']/following-sibling::div/button"
        )
        self.scroll_and_js_click(button_locator, f"시작 대화 삭제 버튼 (인덱스 {index})")

    def is_starter_input_present(self, index):
        locator = (By.NAME, f"conversationStarters.{index}.value")
        return self.find(locator, f"시작 대화 입력창 (인덱스 {index})", timeout=1) is not None

    def wait_for_starter_count_to_be(self, expected_count):
        try:
            self.wait.until(
                lambda d: len(d.find_elements(*self.STARTER_INPUTS_ALL)) == expected_count
            )
            return True
        except Exception as e:
            self.handle_exception(e, f"시작 대화 입력창 개수({expected_count}) 대기")

    def upload_profile_image(self, file_path):
        self.click(self.IMAGE_PLUS_BUTTON, "프로필 이미지 추가 버튼")
        self.click(self.IMAGE_UPLOAD_MENU_ITEM, "사진 업로드 메뉴")
        file_input = self.find(self.IMAGE_INPUT, "이미지 파일 입력")
        file_input.send_keys(file_path)

    def is_profile_image_uploaded(self):
        element = self.wait_visible(self.UPLOADED_IMAGE_IMG, "업로드된 프로필 이미지")
        src_attribute = element.get_attribute("src")
        return src_attribute and "blob.core.windows.net" in src_attribute

    def upload_knowledge_file(self, file_path):
        file_input = self.find(self.KNOWLEDGE_FILE_INPUT, "지식 파일 입력")
        file_input.send_keys(file_path)

    def is_knowledge_file_uploaded(self, filename):
        upload_success_locator = (
            By.XPATH,
            f"//div[contains(@class, 'css-16tg48q')][normalize-space(.//p)='{filename}' and contains(.//span, '성공')]"
        )
        try:
            self.wait_visible(upload_success_locator, f"'{filename}' 파일 업로드 성공", timeout=30)
            return True
        except Exception as e:
            self.driver.save_screenshot(f"upload_failure_{filename}.png")
            raise

    def get_conversation_starter_element(self, index):
        locator = (By.NAME, f"conversationStarters.{index}.value")
        return self.wait_visible(locator, f"시작 대화 요소 (인덱스 {index})")

    def get_preview_name(self):
        return self.wait_visible(self.PREVIEW_NAME, "미리보기 이름").text

    def get_preview_description(self):
        return self.wait_visible(self.PREVIEW_DESCRIPTION, "미리보기 설명").text

    def is_preview_starter_displayed(self, starter_text):
        locator = (
            By.XPATH, f"//div[contains(@class, 'MuiPaper-root') and @type='button']//p[text()='{starter_text}']")
        return self.wait_visible(locator, f"미리보기 시작 대화 '{starter_text}'")

    def get_chat_tab_text(self):
        return self.wait_visible(self.CHAT_TAB, "채팅 탭").text

    def get_settings_tab_text(self):
        return self.wait_visible(self.SETTINGS_TAB, "설정 탭").text

    def _get_label_text(self, input_name):
        locator = (
            By.XPATH, f"//input[@name='{input_name}']/ancestor::div[contains(@class, 'MuiFormControl-root')]//label")
        return self.wait_visible(locator, f"'{input_name}' 입력 레이블").text

    def _get_placeholder_text(self, locator):
        return self.find(locator, "플레이스홀더").get_attribute("placeholder")

    def get_name_label_text(self):
        return self._get_label_text("name")

    def get_name_placeholder_text(self):
        return self._get_placeholder_text(self.NAME_INPUT)

    def get_description_label_text(self):
        return self._get_label_text("description")

    def get_description_placeholder_text(self):
        return self._get_placeholder_text(self.DESCRIPTION_INPUT)

    def get_rules_label_text(self):
        locator = (
            By.XPATH, f"//textarea[@name='systemPrompt']/ancestor::div[contains(@class, 'MuiFormControl-root')]//label")
        return self.wait_visible(locator, "규칙 입력 레이블").text

    def get_rules_placeholder_text(self):
        locator = (By.NAME, "systemPrompt")
        return self._get_placeholder_text(locator)

    def get_starter_label_text(self):
        return self._get_label_text("conversationStarters.0.value")

    def get_starter_placeholder_text(self):
        return self._get_placeholder_text(self.STARTER_INPUT_0)

    def get_knowledge_title_text(self):
        return self.wait_visible(self.KNOWLEDGE_TITLE, "지식 섹션 제목").text

    def get_features_title_text(self):
        legend = self.find(self.FEATURES_FIELDSET, "기능 필드셋").find_element(By.TAG_NAME, "legend")
        return legend.text

    def get_create_button_text(self):
        return self.wait_visible(self.CREATE_BUTTON, "만들기 버튼").text

    def get_name_input_value(self):
        return self.find(self.NAME_INPUT, "이름 입력 값").get_attribute("value")

    def _get_toggle_label_text_by_value(self, value_name):
        locator = (By.XPATH,
                   f"//label[.//input[@name='toolIds' and @value='{value_name}']]//span[contains(@class, 'MuiFormControlLabel-label')]")
        return self.wait_visible(locator, f"'{value_name}' 토글 레이블").text

    def get_web_search_label_text(self):
        return self._get_toggle_label_text_by_value("web_search")

    def get_web_browsing_label_text(self):
        return self._get_toggle_label_text_by_value("web_browsing")

    def get_image_generation_label_text(self):
        return self._get_toggle_label_text_by_value("image_generation")

    def get_code_execution_label_text(self):
        return self._get_toggle_label_text_by_value("code_execution")

    def click_chat_tab(self):
        self.click(self.CHAT_TAB, "채팅 탭")
        self.wait_visible(self.CHAT_TAB_INPUT, "채팅 탭 입력란")

    def get_chat_welcome_message(self):
        return self.wait_visible(self.CHAT_TAB_WELCOME_MESSAGE, "채팅 환영 메시지").text

    def get_chat_placeholder_text(self):
        return self.find(self.CHAT_TAB_INPUT, "채팅 플레이스홀더").get_attribute("placeholder")

    def get_preview_title_text(self):
        return self.wait_visible(self.PREVIEW_TITLE_TEXT, "미리보기 제목").text

    def get_preview_placeholder_text(self):
        return self.find(self.PREVIEW_CHAT_INPUT, "미리보기 채팅 플레이스홀더").get_attribute("placeholder")