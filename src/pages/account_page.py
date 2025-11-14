import time
import platform
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys

class AccountPage:
    URL = "https://accounts.elice.io/"
    PROFILE_ICON = (By.CSS_SELECTOR, "button.MuiAvatar-root.MuiAvatar-circular.MuiAvatar-colorDefault")
    ACCOUNT_MANAGE_MENU = (By.XPATH, "//span[contains(text(), 'Account Management') or contains(text(), '계정 관리')]")
    BASIC_INFO_HEADER = (By.XPATH, "//h2[normalize-space(.)='기본 정보']")
    PROFILE_IMG = (By.XPATH, "//a[contains(., '크레딧')]/following-sibling::button")
    ACCOUNT_BUTTON = (By.CSS_SELECTOR, 'a[href="https://accounts.elice.io"] span.MuiListItemText-primary')
    
    def __init__(self, driver):
        self.driver = driver
    
    def load(self):
        self.driver.get(self.URL)
        try:
            WebDriverWait(self.driver, 10).until(
EC.presence_of_element_located(self.BASIC_INFO_HEADER)
            )
        except TimeoutException:
            raise Exception("계정관리 페이지를 로드하지 못했거나, 페이지 헤더를 찾지 못했습니다.")

    def _get_field_text(self, label_text):
        xpath = f"//tr[normalize-space(td[1])='{label_text}']//p"
        wait = WebDriverWait(self.driver, 20)
        try:
            element = wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
            text = element.text.strip()
            print(f"{label_text} 값: {text}")
            return text
        except TimeoutException:
            print(f"{label_text} 항목을 찾지 못했습니다. (XPath: {xpath})")
            return None

    def get_name(self):
        return self._get_field_text("이름")

    def get_email(self):
        return self._get_field_text("이메일")

    def get_phone(self):
        return self._get_field_text("휴대폰 번호")



#TC-ACCOUNT-003~007
    def edit_name(self, new_name):
        wait = WebDriverWait(self.driver, 10)
        try:
            edit_button = wait.until(EC.element_to_be_clickable((
                By.XPATH,
                "//tr[td[normalize-space()='이름']]//button[@type='button']"
        )))
            edit_button.click()
            print("이름 수정 버튼 클릭 완료")

            name_input = wait.until(EC.visibility_of_element_located((
            By.XPATH, "//input[@name='fullname' or @placeholder='김토끼']"
)))
            name_input.click()
            if platform.system() == "Darwin":  # macOS
                name_input.send_keys(Keys.COMMAND, "a")
                name_input.send_keys(Keys.BACK_SPACE)
            else:  # Windows / Linux
                name_input.send_keys(Keys.CONTROL, "a")
                name_input.send_keys(Keys.DELETE)
            print("기존 이름 삭제 완료")
            name_input.send_keys(new_name)
            print(f"새 이름 입력 완료 → {new_name}")

            save_button = wait.until(EC.element_to_be_clickable((
                By.XPATH, "//button[normalize-space()='완료']"
        )))
            save_button.click()
            print("완료 버튼 클릭 완료")
            
            wait.until(EC.text_to_be_present_in_element(
                (By.XPATH, "//tr[td[normalize-space()='이름']]//p"), new_name
            ))
            print("이름 변경 반영 완료")
            
        except TimeoutException:
            print("이름 수정 아이콘을 찾지 못했습니다. (XPath 또는 로딩시간 확인 필요)")
        except Exception as e:
            print("이름 변경 중 오류:", e)
            
    # 현재 표시된 이름 반환 (검증용)
    def get_current_name(self):
        wait = WebDriverWait(self.driver, 10)
        try:
            name_element = wait.until(EC.visibility_of_element_located((
                By.XPATH, "//tr[td[normalize-space()='이름']]//p"
            )))
            name_text = name_element.text.strip()
            print(f"현재 이름: {name_text}")
            return name_text
        except TimeoutException:
            print("현재 이름 요소를 찾지 못했습니다.")
            return None      
        
        
    #TC-ACCOUNT-008
    def edit_email(self, invalid_email):
    #잘못된 이메일 입력 시 인증메일 발송 버튼이 비활성화되는지 확인
        wait = WebDriverWait(self.driver, 10)
        try:
            edit_button = wait.until(EC.element_to_be_clickable((
                By.XPATH, "//tr[td[normalize-space()='이메일']]//button[@type='button']"
            )))
            edit_button.click()
            print("이메일 수정 버튼 클릭 완료")

            email_input = wait.until(EC.visibility_of_element_located((
                By.XPATH, "//input[@name='to' or @type='email']"
            )))
            email_input.click()
            email_input.send_keys(Keys.CONTROL, "a")
            email_input.send_keys(Keys.DELETE)
            print("기존 이메일 삭제 완료")

            email_input.send_keys(invalid_email)
            print(f"새 이메일 입력 완료 → {invalid_email}")

            send_button = wait.until(EC.presence_of_element_located((
                By.XPATH, "//button[contains(text(),'인증메일 발송')]"
            )))

            disabled = send_button.get_attribute("disabled")
            if disabled is not None:
                print("인증메일 발송 버튼이 비활성화됨 (정상 동작)")
                return True
            else:
                print("인증메일 발송 버튼이 활성화됨 (비정상 동작)")
                return False

        except TimeoutException:
            print("이메일 입력 요소를 찾지 못했습니다. (XPath 확인 필요)")
            return False
        except Exception as e:
            print(f"이메일 변경 테스트 중 오류 발생: {e}")
            return False

    # TC-ACCOUNT-009~012
    def _open_phone_editor(self):
        wait = WebDriverWait(self.driver, 10)
        btn = wait.until(EC.element_to_be_clickable((
            By.XPATH, "//tr[td[normalize-space()='휴대폰 번호']]//button[@type='button']"
        )))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", btn)
        time.sleep(0.5)
        try:
            btn.click()
        except Exception:
            # 버튼 클릭 가로막히면 JS로 클릭
            self.driver.execute_script("arguments[0].click();", btn)
        print("휴대폰 번호 수정 버튼 클릭 완료")

    def _phone_input_el(self):
        # 휴대폰 번호 입력창 (리렌더 대응 포함)
        for _ in range(2):
            try:
                return WebDriverWait(self.driver, 5).until(
                    EC.visibility_of_element_located((By.XPATH,
                        "//tr[td[normalize-space()='휴대폰 번호']]//input[@type='text' or @name='phone']"))
                )
            except TimeoutException:
                print("입력창 재탐색 중...")
                time.sleep(1)
        raise TimeoutException("휴대폰 입력창을 찾을 수 없습니다.")

    def set_phone_input(self, text: str):
        #기존 내용 삭제 후 새 값 입력
        self._open_phone_editor()
        el = self._phone_input_el()
        el.click()
        el.send_keys(Keys.CONTROL, "a")
        el.send_keys(Keys.DELETE)
        el.send_keys(text)
        print(f"입력된 휴대폰 번호: {text}")

    def get_phone_value(self) -> str:
        #입력창 표시값 (자동 하이픈 변환 확인용)
        return self._phone_input_el().get_attribute("value") or ""

    def is_request_btn_enabled(self) -> bool:
        #'인증 요청' 버튼 활성화 여부
        btn = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//button[contains(text(),'인증 요청')]"))
        )
        return btn.is_enabled()

    def get_duplicate_error_text(self) -> str | None:
        #중복 번호 오류 메시지 --> 메시지 부분일치
        try:
            el = WebDriverWait(self.driver, 3).until(
                EC.visibility_of_element_located((By.XPATH, "//*[contains(text(),'이미 사용중인 핸드폰 번호')]"))
            )
            return el.text.strip()
        except TimeoutException:
            return None

    def cancel_phone_edit_if_visible(self):
        #열려있을 경우 '취소' 버튼 클릭
        try:
            WebDriverWait(self.driver, 2).until(
                EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='취소']"))
            ).click()
            print("번호 수정 취소 버튼 클릭 완료")
        except:
            pass

    #TC-ACCOUNT-013-1
    def edit_password_fields(self, current_pw: str, new_pw: str):
        wait = WebDriverWait(self.driver, 10)

        edit_button = wait.until(EC.element_to_be_clickable((
            By.XPATH, "//tr[td[normalize-space()='비밀번호']]//button[@type='button']"
        )))
        edit_button.click()
        print("비밀번호 수정 버튼 클릭 완료")

        current_pw_input = wait.until(EC.visibility_of_element_located((
            By.XPATH, "//input[@name='password' or @id='PasswordTextField-cx9q0kyv869']"
        )))
        current_pw_input.click()
        current_pw_input.send_keys(Keys.CONTROL, "a")
        current_pw_input.send_keys(Keys.DELETE)
        current_pw_input.send_keys(current_pw)
        print(f"현재 비밀번호 입력 완료 → {current_pw}")

        new_pw_input = wait.until(EC.visibility_of_element_located((
            By.XPATH, "//input[@name='newPassword' or @id='PasswordTextField-1dh8zgk9vyjb']"
        )))
        new_pw_input.click()
        new_pw_input.send_keys(Keys.CONTROL, "a")
        new_pw_input.send_keys(Keys.DELETE)
        new_pw_input.send_keys(new_pw)
        print(f"새 비밀번호 입력 완료 → {new_pw}")

        complete_btn = wait.until(EC.presence_of_element_located((
            By.XPATH, "//button[normalize-space()='완료']"
        )))

        return complete_btn.is_enabled()

# TC-ACCOUNT-013-2
    def get_password_error_text(self) -> str | None:
        try:
            el = WebDriverWait(self.driver, 3).until(
                EC.visibility_of_element_located((By.XPATH,
                    "//*[contains(text(),'비밀번호를 더 강력하게 만들어주세요')]"
                ))
            )
            return el.text.strip()
        except TimeoutException:
            return None
        
    def open_profile_menu(self):
        """프로필 이미지를 클릭해 메뉴 열기"""
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.PROFILE_IMG)
        ).click()
        # 메뉴가 열릴 때까지 기다림
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.ACCOUNT_BUTTON)
        )
        
    def click_account(self):
        """계정 관리 버튼 클릭 → 새 창으로 전환"""
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.ACCOUNT_BUTTON)
        ).click()
        # 새 창이 열릴 때까지 대기
        WebDriverWait(self.driver, 10).until(lambda d: len(d.window_handles) > 1)
        # 새 창으로 전환
        self.driver.switch_to.window(self.driver.window_handles[-1])
        
    def new_page(self):
        """새 창으로 전환"""
        # 새 창이 열릴 때까지 대기
        WebDriverWait(self.driver, 10).until(lambda d: len(d.window_handles) > 1)

        # 새 창으로 전환
        self.driver.switch_to.window(self.driver.window_handles[-1])
