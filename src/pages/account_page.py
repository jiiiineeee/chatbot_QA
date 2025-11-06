from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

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
            raise Exception("AI 에이전트 목록 페이지를 로드하지 못했거나, 페이지 헤더를 찾지 못했습니다.")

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
        # 1️⃣ '이름' 행 안의 연필(svg 아이콘) 클릭
            edit_icon = wait.until(EC.element_to_be_clickable((
                By.XPATH,
                "//tr[td[normalize-space()='이름']]//svg[@data-testid='EditOutlinedIcon']"
        )))
            edit_icon.click()
            print("✏️ 이름 수정 아이콘 클릭 완료")

        # 2️⃣ 입력창 대기 후 기존 이름 삭제 + 새 이름 입력
            name_input = wait.until(EC.visibility_of_element_located((
            By.XPATH, "//tr[td[normalize-space()='이름']]//input"
        )))
            name_input.click()
            name_input.clear()
            name_input.send_keys(new_name)
            print(f"📝 새 이름 입력 완료 → {new_name}")

        # 3️⃣ 저장 버튼 클릭
            save_button = wait.until(EC.element_to_be_clickable((
                By.XPATH, "//button[normalize-space()='저장']"
        )))
            save_button.click()
            print("💾 저장 버튼 클릭 완료")

        except TimeoutException:
            print("⚠️ 이름 수정 아이콘을 찾지 못했습니다. (XPath 또는 로딩시간 확인 필요)")
        except Exception as e:
            print("❌ 이름 변경 중 오류:", e)



