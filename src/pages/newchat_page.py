import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementNotInteractableException,TimeoutException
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
    PLUS_SVG = (By.CSS_SELECTOR, "button.MuiIconButton-root svg[data-icon='plus']")
    PLUS_BUTTON = By.XPATH, "./ancestor::button[1]"
    IMG_TEXT_CHECK = By.XPATH, "//p[@id='step-Advanced Image Generation']"
    IMG_CHECK = By.CSS_SELECTOR, "img.cursor-pointer.inline-image"
    DEEP_RESEARCH_CARD  = (By.XPATH, "//*[contains(@class,'tracking-tight')][contains(normalize-space(.), '심층 조사')]")
    DEEP_RESEARCH_USING = (By.XPATH,"//button[contains(., 'Deep Research')]")
    QUIZ_CREATE = (By.XPATH,"//div[contains(@class, 'text-lg') and contains(., '퀴즈 생성')]")
    QUIZ_GENERATION = (By.XPATH,"//button[contains(., 'Quiz Generation')]")
    PPT_CREATE = (By.XPATH, "//button[.//span//*[name()='svg' and contains(@class,'lucide-play')]]")
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
 
    def click_plus_button(self):
        try:
            btn = self.wait.until(
                EC.element_to_be_clickable(
                    self.PLUS_SVG
                )
            )
            btn = btn.find_element(*self.PLUS_BUTTON)
            btn.click()

        except TimeoutException:
            raise Exception("아이콘 버튼을 찾을 수 없습니다.")
        except ElementNotInteractableException:
            raise Exception("아이콘 버튼이 보이지만 클릭할 수 없는 상태입니다.")
        
    def click_menu(self, menu):
        xpath = f"//span[text()='{menu}']/ancestor::div[1]"
        self.wait.until(
            EC.element_to_be_clickable((By.XPATH, xpath))
        ).click()
        
    def enter_message(self,text):
        message_input = self.wait.until(
        EC.element_to_be_clickable(self.MESSAGE_INPUT))
        message_input.click()
        message_input.send_keys(text)
        
    def click_chat_submit(self):
        button = self.wait.until(EC.element_to_be_clickable(self.CHAT_SUBMIT_BUTTON))
        button.click()
        
    def get_modal_text(self):
        modal_message = self.wait.until(
        EC.element_to_be_clickable(self.MODAL_TEXT))
        return modal_message.text.strip()
    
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
        
        
    # 파일 업로드
    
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
        
    # 이미지 생성
        
    def img_make_wait_for_response(self, timeout: int = 120):
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(self.IMG_CHECK)
            )
        except TimeoutException:
            return False
        
    # 심층 조사
     
    def check_deep_search_response(self):
        try:
            using = self.wait.until(EC.presence_of_element_located(self.DEEP_RESEARCH_USING))
            print("✅ USING:", using.text)

            card = self.wait.until(EC.presence_of_element_located(self.DEEP_RESEARCH_CARD))
            print("✅ CARD:", card.text)

            return True
        except TimeoutException:
            return False
    
    #퀴즈생성
           
    def create_quiz_response(self, timeout: int = 120):
        try:
            # Quiz Generation 버튼이 나타날 때까지 대기
            quiz_btn = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(self.QUIZ_GENERATION)
            )

            # 스크롤 후 클릭 (JS 클릭은 동적 요소에서 더 안정적)
            self.driver.execute_script("arguments[0].scrollIntoView(true);", quiz_btn)
            self.driver.execute_script("arguments[0].click();", quiz_btn)
            print("▶️ 'Quiz Generation' 버튼 클릭 완료")

            
            # 요소가 DOM에 생길 때까지 대기
            WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(self.QUIZ_CREATE)
        )
            print("✅ 퀴즈 생성 완료 요소 감지됨")
            return True
        except Exception:
            raise Exception("제한시간 내에 퀴즈 생성 완료 요소를 찾지 못했습니다.")

        
    #PPT생성
           
    def create_ppt_response(self, timeout: int = 350):
        try:
        # 버튼이 DOM에 생길 때까지 대기
            ppt_create = WebDriverWait(self.driver, 20).until(
            EC.presence_of_element_located(self.PPT_CREATE)
        )

        # 스크롤 후 JS 클릭
            self.driver.execute_script("arguments[0].scrollIntoView(true);", ppt_create)
            self.driver.execute_script("arguments[0].click();", ppt_create)

        # 완료 문구 확인
            answer = WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//p[contains(text(), '프레젠테이션 생성이 완료되었습니다')]")
            )
        )
            print("answer: ", answer.text)
            return answer.text

        except Exception:
            raise Exception("제한시간 내에 텍스트를 찾지 못했습니다.")         