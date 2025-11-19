from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

        # 공통 예외 처리
    def handle_exception(self, e, action_desc):
        error_type = type(e).__name__          # 예: TimeoutException
        original_msg = str(e)                  # 원래 에러 메시지

        raise Exception(
            f"[FAIL] {action_desc} 실패 | "
            f"원인: {error_type} | "
            f"원본 메시지: {original_msg}"
        ) from e
        
    # 요소 찾기
    def find(self, locator, desc, timeout=10):
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
        except Exception as e:
            self.handle_exception(e, f"요소 찾기: {desc}")

    # 클릭
    def click(self, locator, desc, timeout=10):
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            element.click()
        except Exception as e:
            self.handle_exception(e, f"클릭: {desc}")

    # 텍스트 입력
    def send_keys(self, locator, text, desc, timeout=10):
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            element.click()
            element.clear()
            element.send_keys(text)
        except Exception as e:
            self.handle_exception(e, f"텍스트 입력: {desc}")
            
    # 요소가 보일 때까지 대기
    def wait_visible(self, locator, desc, timeout=10):
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
        except Exception as e:
            self.handle_exception(e, f"가시성 대기: {desc}")

    # JS 강제 클릭
    def js_click(self, locator, desc):
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            self.driver.execute_script("arguments[0].click();", element)
        except Exception as e:
            self.handle_exception(e, f"JS 클릭: {desc}")

    # 스크롤 + JS 클릭
    def scroll_and_js_click(self, locator, desc):
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            self.driver.execute_script("arguments[0].click();", element)
        except Exception as e:
            self.handle_exception(e, f"스크롤 + JS 클릭: {desc}")

    # URL 이동
    def load_url(self, url, desc="페이지 로드"):
        try:
            self.driver.get(url)
        except Exception as e:
            self.handle_exception(e, f"{desc} ({url})")