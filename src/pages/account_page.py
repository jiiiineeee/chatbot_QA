import platform
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
from selenium.webdriver.support import expected_conditions as EC

from src.pages.base_page import BasePage


class AccountPage(BasePage):
    URL = "https://accounts.elice.io/"

    # Locators
    BASIC_INFO_HEADER = (By.XPATH, "//h2[normalize-space(.)='기본 정보']")
    NAME_EDIT_BTN = (By.XPATH, "//tr[td[normalize-space()='이름']]//button[@type='button']")
    NAME_INPUT = (By.XPATH, "//input[@name='fullname' or @placeholder='김토끼']")
    NAME_TEXT = (By.XPATH, "//tr[td[normalize-space()='이름']]//p")

    EMAIL_EDIT_BTN = (By.XPATH, "//tr[td[normalize-space()='이메일']]//button[@type='button']")
    EMAIL_INPUT = (By.XPATH, "//input[@name='to' or @type='email']")
    EMAIL_SEND_BTN = (By.XPATH, "//button[contains(text(),'인증메일 발송')]")

    PHONE_EDIT_BTN = (By.XPATH, "//tr[td[normalize-space()='휴대폰 번호']]//button[@type='button']")
    PHONE_INPUT = (By.XPATH, "//tr[td[normalize-space()='휴대폰 번호']]//input")
    PHONE_REQUEST_BTN = (By.XPATH, "//button[contains(text(),'인증 요청')]")
    PHONE_CANCEL_BTN = (By.XPATH, "//button[normalize-space()='취소']")

    PW_EDIT_BTN = (By.XPATH, "//tr[td[normalize-space()='비밀번호']]//button")
    PW_CURRENT_INPUT = (By.XPATH, "//input[@name='password']")
    PW_NEW_INPUT = (By.XPATH, "//input[@name='newPassword']")
    PW_COMPLETE_BTN = (By.XPATH, "//button[normalize-space()='완료']")
    PW_ERROR_TEXT = (By.XPATH, "//*[contains(text(),'비밀번호를 더 강력하게 만들어주세요')]")

    def __init__(self, driver):
        super().__init__(driver)   

   
    def load(self):
        """계정관리 페이지 로드"""
        self.load_url(self.URL, "계정관리 페이지 열기")   
        self.wait_visible(self.BASIC_INFO_HEADER, "기본정보 헤더")  

   
    def _get_field_text(self, label):
        locator = (By.XPATH, f"//tr[normalize-space(td[1])='{label}']//p")
        el = self.wait_visible(locator, f"{label} 필드 텍스트")   
        return el.text.strip()

    def get_name(self):
        return self._get_field_text("이름")

    def get_email(self):
        return self._get_field_text("이메일")

    def get_phone(self):
        return self._get_field_text("휴대폰 번호")

    
    def edit_name(self, new_name):
        self.click(self.NAME_EDIT_BTN, "이름 수정 버튼")    

        name_input = self.wait_visible(self.NAME_INPUT, "이름 입력창")  

        # 전체 선택 후 삭제
        if platform.system() == "Darwin":
            name_input.send_keys(Keys.COMMAND, "a")
        else:
            name_input.send_keys(Keys.CONTROL, "a")
        name_input.send_keys(Keys.DELETE)

        name_input.send_keys(new_name)

        self.click(self.PW_COMPLETE_BTN, "이름 저장 버튼(완료)")   

        self.wait_visible(self.NAME_TEXT, "변경된 이름") 

    def get_current_name(self):
        el = self.wait_visible(self.NAME_TEXT, "현재 이름 표시")   
        return el.text.strip()


    def edit_email(self, invalid_email):
        self.click(self.EMAIL_EDIT_BTN, "이메일 수정 버튼")      

        email_input = self.wait_visible(self.EMAIL_INPUT, "이메일 입력창") 

        email_input.send_keys(Keys.CONTROL, "a")
        email_input.send_keys(Keys.DELETE)
        email_input.send_keys(invalid_email)

        btn = self.find(self.EMAIL_SEND_BTN, "인증메일 발송 버튼")  

        return btn.get_attribute("disabled") is not None

    
    def _open_phone_editor(self):
        self.scroll_and_js_click(self.PHONE_EDIT_BTN, "휴대폰 수정 버튼") 

    def set_phone_input(self, text):
        self._open_phone_editor()
        input_el = self.wait_visible(self.PHONE_INPUT, "휴대폰 입력창")  

        input_el.send_keys(Keys.CONTROL, "a")
        input_el.send_keys(Keys.DELETE)
        input_el.send_keys(text)

    def get_phone_value(self):
        input_el = self.wait_visible(self.PHONE_INPUT, "휴대폰 입력값 읽기") 
        return input_el.get_attribute("value") or ""

    def is_request_btn_enabled(self):
        btn = self.find(self.PHONE_REQUEST_BTN, "인증 요청 버튼")   
        return btn.is_enabled()

    def edit_password_fields(self, current_pw, new_pw):
        self.click(self.PW_EDIT_BTN, "비밀번호 수정 버튼")  

        current_input = self.wait_visible(self.PW_CURRENT_INPUT, "현재 비밀번호 입력")
        new_input = self.wait_visible(self.PW_NEW_INPUT, "새 비밀번호 입력")        

        current_input.send_keys(Keys.CONTROL, "a")
        current_input.send_keys(Keys.DELETE)
        current_input.send_keys(current_pw)

        new_input.send_keys(Keys.CONTROL, "a")
        new_input.send_keys(Keys.DELETE)
        new_input.send_keys(new_pw)

        complete_btn = self.find(self.PW_COMPLETE_BTN, "비밀번호 완료 버튼")  
        return complete_btn.is_enabled()

    def get_password_error_text(self):
        try:
            el = self.wait_visible(self.PW_ERROR_TEXT, "비밀번호 오류 문구")  
            return el.text.strip()
        except Exception:
            return None

    def open_profile_menu(self):
        self.wait_clickable(self.PROFILE_IMG).click()
        self.wait_present(self.ACCOUNT_BUTTON)

    def click_account(self):
        self.wait_clickable(self.ACCOUNT_BUTTON).click()
        self.wait.until(lambda d: len(d.window_handles) > 1)
        self.driver.switch_to.window(self.driver.window_handles[-1])

    def new_page(self):
        self.wait.until(lambda d: len(d.window_handles) > 1)
        self.driver.switch_to.window(self.driver.window_handles[-1])