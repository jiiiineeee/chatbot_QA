import time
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
            print(f"✅ {label_text} 값: {text}")
            return text
        except TimeoutException:
            print(f"⚠️ {label_text} 항목을 찾지 못했습니다. (XPath: {xpath})")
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



