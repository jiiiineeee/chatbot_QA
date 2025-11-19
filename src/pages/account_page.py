import platform

from selenium.common.exceptions import (TimeoutException,ElementClickInterceptedException,)
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class AccountPage:
    URL = "https://accounts.elice.io/"

    PROFILE_ICON = (By.CSS_SELECTOR, "button.MuiAvatar-root.MuiAvatar-circular.MuiAvatar-colorDefault")
    ACCOUNT_MANAGE_MENU = (By.XPATH, "//span[contains(text(), 'Account Management') or contains(text(), '계정 관리')]")
    BASIC_INFO_HEADER = (By.XPATH, "//h2[normalize-space(.)='기본 정보']")
    PROFILE_IMG = (By.XPATH, "//a[contains(., '크레딧')]/following-sibling::button")
    ACCOUNT_BUTTON = (By.CSS_SELECTOR, 'a[href="https://accounts.elice.io"] span.MuiListItemText-primary')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def wait_visible(self, locator, timeout=10):
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
        except TimeoutException:
            raise TimeoutException(f"요소 표시 실패: {locator}")

    def wait_present(self, locator, timeout=10):
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
        except TimeoutException:
            raise TimeoutException(f"요소 로드 실패: {locator}")

    def wait_clickable(self, locator, timeout=10):
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
        except TimeoutException:
            raise TimeoutException(f"요소 클릭 불가: {locator}")

    def load(self):
        self.driver.get(self.URL)
        try:
            self.wait_visible(self.BASIC_INFO_HEADER)
        except TimeoutException:
            raise TimeoutException("계정관리 페이지 로드 실패: 기본 정보 헤더 없음")

    def _get_field_text(self, label_text):
        xpath = f"//tr[normalize-space(td[1])='{label_text}']//p"
        try:
            element = WebDriverWait(self.driver, 15).until(
                EC.presence_of_element_located((By.XPATH, xpath))
            )
            return element.text.strip()
        except TimeoutException:
            raise TimeoutException(f"'{label_text}' 필드를 불러오지 못했습니다.")

    def get_name(self):
        return self._get_field_text("이름")

    def get_email(self):
        return self._get_field_text("이메일")

    def get_phone(self):
        return self._get_field_text("휴대폰 번호")

    def edit_name(self, new_name):
        try:
            edit_btn = self.wait_clickable(
                (By.XPATH, "//tr[td[normalize-space()='이름']]//button[@type='button']")
            )
            edit_btn.click()

            name_input = self.wait_visible(
                (By.XPATH, "//input[@name='fullname' or @placeholder='김토끼']")
            )

            if platform.system() == "Darwin":
                name_input.send_keys(Keys.COMMAND, "a")
            else:
                name_input.send_keys(Keys.CONTROL, "a")
            name_input.send_keys(Keys.DELETE)

            name_input.send_keys(new_name)

            save_btn = self.wait_clickable(
                (By.XPATH, "//button[normalize-space()='완료']")
            )
            save_btn.click()

            WebDriverWait(self.driver, 10).until(
                EC.text_to_be_present_in_element(
                    (By.XPATH, "//tr[td[normalize-space()='이름']]//p"), new_name
                )
            )

        except TimeoutException:
            raise TimeoutException(f"이름 변경 실패: '{new_name}'")

    def get_current_name(self):
        try:
            el = self.wait_visible(
                (By.XPATH, "//tr[td[normalize-space()='이름']]//p")
            )
            return el.text.strip()
        except TimeoutException:
            raise TimeoutException("현재 이름을 불러올 수 없습니다.")

    def edit_email(self, invalid_email):
        try:
            edit_btn = self.wait_clickable(
                (By.XPATH, "//tr[td[normalize-space()='이메일']]//button[@type='button']")
            )
            edit_btn.click()

            email_input = self.wait_visible(
                (By.XPATH, "//input[@name='to' or @type='email']")
            )

            email_input.send_keys(Keys.CONTROL, "a")
            email_input.send_keys(Keys.DELETE)
            email_input.send_keys(invalid_email)

            send_btn = self.wait_present(
                (By.XPATH, "//button[contains(text(),'인증메일 발송')]")
            )

            return send_btn.get_attribute("disabled") is not None

        except TimeoutException:
            raise TimeoutException("이메일 수정 중 오류 발생")

    def _open_phone_editor(self):
        btn = self.wait_clickable(
            (By.XPATH, "//tr[td[normalize-space()='휴대폰 번호']]//button[@type='button']")
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", btn)

        try:
            btn.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", btn)

    def _phone_input_el(self):
        for _ in range(2):
            try:
                return self.wait_visible(
                    (By.XPATH, "//tr[td[normalize-space()='휴대폰 번호']]//input")
                )
            except TimeoutException:
                pass
        raise TimeoutException("휴대폰 입력창을 찾을 수 없습니다.")

    def set_phone_input(self, text):
        self._open_phone_editor()
        el = self._phone_input_el()
        el.send_keys(Keys.CONTROL, "a")
        el.send_keys(Keys.DELETE)
        el.send_keys(text)

    def get_phone_value(self):
        return self._phone_input_el().get_attribute("value") or ""

    def is_request_btn_enabled(self):
        btn = self.wait_present(
            (By.XPATH, "//button[contains(text(),'인증 요청')]")
        )
        return btn.is_enabled()

    def cancel_phone_edit_if_visible(self):
        try:
            cancel = WebDriverWait(self.driver, 2).until(
                EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='취소']"))
            )
            cancel.click()
        except TimeoutException:
            pass

    def edit_password_fields(self, current_pw, new_pw):
        wait = WebDriverWait(self.driver, 10)

        edit_btn = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//tr[td[normalize-space()='비밀번호']]//button[@type='button']")
            )
        )
        edit_btn.click()

        current_input = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//input[@name='password' or contains(@id,'PasswordTextField')]")
            )
        )
        current_input.send_keys(Keys.CONTROL, "a")
        current_input.send_keys(Keys.DELETE)
        current_input.send_keys(current_pw)

        new_input = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//input[@name='newPassword' or contains(@id,'PasswordTextField')]")
            )
        )
        new_input.send_keys(Keys.CONTROL, "a")
        new_input.send_keys(Keys.DELETE)
        new_input.send_keys(new_pw)

        complete_btn = wait.until(
            EC.presence_of_element_located((By.XPATH, "//button[normalize-space()='완료']"))
        )

        return complete_btn.is_enabled()

    def get_password_error_text(self):
        try:
            el = WebDriverWait(self.driver, 3).until(
                EC.visibility_of_element_located(
                    (By.XPATH, "//*[contains(text(),'비밀번호를 더 강력하게 만들어주세요')]")
                )
            )
            return el.text.strip()
        except TimeoutException:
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
