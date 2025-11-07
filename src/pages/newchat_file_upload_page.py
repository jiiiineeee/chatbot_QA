import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from tests.conftest import driver

class newChatPage:
    FILE_INPUT = (By.CSS_SELECTOR, "input[type='file']")
    MESSAGE_INPUT = (
    By.XPATH,
    "//textarea[not(@aria-hidden='true') and contains(@placeholder,'메시지를 입력하세요...')]"
)
    CHAT_SUBMIT_BUTTON = (By.ID, "chat-submit")
    ANSWER = (By.CSS_SELECTOR,"div.ai-message div.prose div.leading-7")
    MODAL_TEXT = (By.CSS_SELECTOR, "[data-title]")
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        
    def upload_file(self,filename):
        # 항상 루트 기준으로 파일 경로를 계산하도록 안전하게 작성
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        file_path = os.path.join(base_dir, "resources", "assets", filename)

        if not os.path.exists(file_path):
            raise FileNotFoundError(f"업로드할 파일을 찾을 수 없습니다: {file_path}")

        file_input = self.wait.until(
            EC.presence_of_element_located(self.FILE_INPUT)
        )
        file_input.send_keys(file_path)
        
    def multi_upload_files(self):
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        assets_dir = os.path.join(base_dir, "resources", "assets")
        # 업로드할 파일 목록
        file_names = [
            "multiple_upload_1.jpg",
            "multiple_upload_2.jpg",
            "multiple_upload_3.jpg",
            "multiple_upload_4.jpg",
            "multiple_upload_5.jpg",
            "multiple_upload_6.jpg",
            "multiple_upload_7.jpg",
            "multiple_upload_8.jpg",
            "multiple_upload_9.jpg",
            "multiple_upload_10.jpg",
        ]

        file_list = [os.path.join(assets_dir, name) for name in file_names]
        
        # 존재하는 파일만 필터링
        valid_files = [path for path in file_list if os.path.exists(path)]
        if not valid_files:
            raise FileNotFoundError("업로드할 파일이 없습니다.")
        
        file_input = self.wait.until(
        EC.presence_of_element_located(self.FILE_INPUT))

        # 여러 파일을 한 번에 업로드
        file_input.send_keys("\n".join(valid_files))
        
    def enter_message(self):
        message_input = self.wait.until(
        EC.element_to_be_clickable(self.MESSAGE_INPUT))
        message_input.click()
        message_input.send_keys("사진에 첨부한것처럼 TC양식 저렇게 작성했는데 더 보충할게 있을까?")
        
    def click_chat_submit(self):
        button = self.wait.until(EC.element_to_be_clickable(self.CHAT_SUBMIT_BUTTON))
        button.click()
        
    def wait_for_response(self, timeout: int = 120):
        try:
            # 답변이 생길 때까지 대기
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(self.ANSWER)
            )

            # 답변 여러개면 최신(마지막)만 사용
            answer_elements = self.driver.find_elements(*self.ANSWER)
            answer = answer_elements[-1].text.strip() if answer_elements else ""
            print("answer: ", answer)
            return answer

        except Exception:
            raise Exception("제한시간 내에 답변 텍스트를 찾지 못했습니다.")
        
    def get_modal_text(self):
        modal_message = self.wait.until(
        EC.element_to_be_clickable(self.MODAL_TEXT))
        return modal_message.text.strip()