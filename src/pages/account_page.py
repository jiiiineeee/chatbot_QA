from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class AccountPage:
    PROFILE_ICON = (By.CSS_SELECTOR, "button.MuiAvatar-root.MuiAvatar-circular.MuiAvatar-colorDefault")
    ACCOUNT_MANAGE_MENU = (By.XPATH, "//span[contains(text(), 'Account Management') or contains(text(), '계정 관리')]")

    def __init__(self, driver):
        self.driver = driver

    def go_to_account_page(self):
        wait = WebDriverWait(self.driver, 10)
        profile_icon = wait.until(EC.element_to_be_clickable(self.PROFILE_ICON))
        profile_icon.click()
        account_menu = wait.until(EC.element_to_be_clickable(self.ACCOUNT_MANAGE_MENU))
        account_menu.click()
        print("계정 관리 페이지 진입 완료!")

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
