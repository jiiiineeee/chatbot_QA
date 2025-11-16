import os,time
from tests.conftest import driver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementNotInteractableException,TimeoutException,StaleElementReferenceException,ElementClickInterceptedException

class NewChatPage:
    FILE_INPUT = (By.CSS_SELECTOR, "input[type='file']")
    MESSAGE_INPUT = (By.CSS_SELECTOR, '#message-composer textarea:not([aria-hidden])')
    CHAT_SUBMIT_BUTTON = (By.ID, "chat-submit")
    ANSWER = (By.CSS_SELECTOR,"div.ai-message div.prose div.leading-7")
    MODAL_TEXT = (By.CSS_SELECTOR, "[data-title]")
    PLUS_SVG = (By.CSS_SELECTOR, "button.MuiIconButton-root svg[data-icon='plus']")
    PLUS_BUTTON = By.XPATH, "./ancestor::button[1]"
    SCROLL_DOWN_BUTTON = (
    By.XPATH,
    "//button[.//*[local-name()='svg' and (contains(@class,'arrow') or contains(@class,'chevron'))]]"
)
    
    IMG_TEXT_CHECK = By.XPATH, "//p[@id='step-Advanced Image Generation']"
    IMG_CHECK = By.CSS_SELECTOR, "img.cursor-pointer.inline-image"

    QUIZ_CREATE = (By.XPATH,"//div[contains(@class, 'text-lg') and contains(., '퀴즈 생성')]")
    QUIZ_GENERATION = (By.XPATH,"//button[contains(., 'Quiz Generation')]")
    PPT_CREATE = (By.XPATH, "//button[.//span//*[name()='svg' and contains(@class,'lucide-play')]]")
    
    DEEP_RESEARCH_BUTTON = (By.XPATH, "//button[span[text()='시작']]")
    DEEP_RESTART_CANCLE_BUTTON = (By.XPATH, "//button[normalize-space(text())='취소']")
    DEEP_RESEARCH_RUNNING = (By.XPATH, "//div[contains(@class,'items-center gap-2')]//span[text()='실행 중']")
    CANCELLED_RUNNING = (By.XPATH, "//div[contains(@class,'items-center gap-2')]//span[text()='취소됨']")
    DEEP_RESEARCH_SUBJECT = (By.CSS_SELECTOR, 'input[placeholder="주제를 입력하세요"]')
    DEEP_RESEARCH_CONTENT = (By.CSS_SELECTOR, 'textarea[placeholder="지시사항을 입력하세요"]')
    
    GOOGLE_SEARCH_USING = (By.CSS_SELECTOR, 'p.loading-shimmer')
    
    CHAT_HISTORY = (By.CSS_SELECTOR, "a[data-index='0']")
    
    EDIT_BUTTON = (By.CSS_SELECTOR, "button.edit-message")
    EDIT_QUESTION = (By.ID, "edit-chat-input")
    EDIT_CONFIRM_BUTTON = (By.CSS_SELECTOR, "button.confirm-edit")
    EDIT_CANCLE_BUTTON = (By.XPATH, "//button[span[text()='취소']]")
    
    QUESTION_TEXT = (
        By.XPATH,
        "//*[@role='article' and ancestor::div[contains(@class,'message-content')]]"
    )
    
    POSITIVE_FEEDBACK_BUTTON = (By.XPATH, "//button[contains(@class, 'positive-feedback')]")
    NEGATIVE_FEEDBACK_BUTTON = (By.CSS_SELECTOR, "button[class*='negative-feedback']")
    FEEDBACK_MESSAGE_BUTTON = (By.XPATH, "//button[contains(@class,'negative-feedback')]/following-sibling::button")
    SUBMIT_FEEDBACK_BUTTON = (By.CSS_SELECTOR, "button#submit-feedback")
    FEEDBACK_CONTENT = (By.CSS_SELECTOR, 'textarea[placeholder="Your feedback..."]')
    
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
        
    def get_modal_text(self, timeout: int = 60):
        try:
            modal_text = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(self.MODAL_TEXT)
            ).text.strip()
            return modal_text
            
        except Exception as e:
            print("실패:", repr(e))
            return False
    
    def wait_for_response(self, timeout: int = 150):
        try:
            # 답변이 생길 때까지 대기
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(self.ANSWER)
            )
            # 렌더링 안정화: visibility까지 재확인
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.ANSWER)
            )
            # 답변 여러개면 최신(마지막)만 사용
            answer_elements = self.driver.find_elements(*self.ANSWER)
            answer = answer_elements[-1].text.strip() if answer_elements else ""
            print("answer: ", answer)
            return answer

        except Exception:
            raise Exception("제한시간 내에 답변 텍스트를 찾지 못했습니다.")
        
    def scroll_down_if_exist(self):
        # 화면에 스크롤 버튼이 있으면 클릭해서 아래로 내림
        try:
            scroll_btn = self.wait.until(
                EC.element_to_be_clickable(self.SCROLL_DOWN_BUTTON)
            )
            scroll_btn.click()
            
            # 스크롤 이후 요소가 갱신되었는지 체크
            self.wait.until_not(
                EC.presence_of_element_located(self.SCROLL_DOWN_BUTTON)
            )
            print("스크롤 버튼 클릭됨")
        except TimeoutException:
            print("스크롤 버튼 없음")
            
    # 파일 업로드
    
    def upload_file(self,filename):
        # 항상 루트 기준으로 파일 경로를 계산하도록 안전하게 작성
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        file_path = os.path.join(base_dir, "resources", "assets", filename)

        if not os.path.exists(file_path):
            raise FileNotFoundError(f"업로드할 파일을 찾을 수 없습니다: {file_path}")

        for attempt in range(2): # 총 2번 시도
            try:
                file_input = self.wait.until(EC.presence_of_element_located(self.FILE_INPUT))
                file_input.send_keys(file_path)
                return True

            except StaleElementReferenceException:
                if attempt == 0:
                    continue  # 첫 번째 실패 → 한 번 더 시도
                else:
                    # 두 번째도 실패하면 그대로 실패 처리
                    raise Exception("파일 업로드 실패: stale element가 2회 연속 발생했습니다.")
        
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
        
    def img_make_filter_wait_for_response(self):
        try:
            self.wait.until(EC.presence_of_element_located(self.IMG_CHECK))
            return False
        except TimeoutException:
            return True
        
    # 심층 조사
        
    def check_deep_search_response(self):
        try:
            subject_input = self.wait.until(
                EC.visibility_of_element_located(self.DEEP_RESEARCH_SUBJECT)
            )
            subject_value = subject_input.get_attribute("value").strip()
            content_input = self.wait.until(
                EC.visibility_of_element_located(self.DEEP_RESEARCH_CONTENT)
            )
            content_value = content_input.get_attribute("value").strip()
            return subject_value and content_value
        except Exception as e:
            print("실패:", repr(e))
            return False
        
    def check_deep_search_running(self):
        self.wait.until(EC.visibility_of_element_located(self.DEEP_RESEARCH_BUTTON)).click()
            
        try:
            self.wait.until(
                EC.visibility_of_element_located(
                    (self.DEEP_RESEARCH_RUNNING)
                )
            )
            return True
        except TimeoutException:
            return False
        
    def check_deep_search_cancle_running(self):
        self.wait.until(EC.visibility_of_element_located(self.DEEP_RESTART_CANCLE_BUTTON)).click()
            
        try:
            self.wait.until(
                EC.visibility_of_element_located(
                    (self.CANCELLED_RUNNING)
                )
            )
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
        
    # 구글 검색
    
    def check_google_search_using(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.GOOGLE_SEARCH_USING)).text.strip()
            return True
        except TimeoutException:
            return False
        
    # 채팅 기본 기능
    
    def check_chat_history(self):
        try:
            self.wait.until(EC.element_to_be_clickable(self.CHAT_HISTORY)).click()
            return True
        except TimeoutException:
            return False
        
    def positive_feedback_click(self):
        try: 
            btn = self.wait.until(
                EC.presence_of_element_located(self.POSITIVE_FEEDBACK_BUTTON)
            )
            # 버튼이 가려져 있어도 강제로 보이게 스크롤
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
            # JS 클릭 (가려져 있어도 클릭 됨)
            self.driver.execute_script("arguments[0].click();", btn)
            return True
        except Exception:
            return False
        
    def negative_feedback_click(self):
        try:
            btn = self.wait.until(
                EC.presence_of_element_located(self.NEGATIVE_FEEDBACK_BUTTON)
            )
            # 버튼이 가려져 있어도 강제로 보이게 스크롤
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
            # JS 클릭 (가려져 있어도 클릭 됨)
            self.driver.execute_script("arguments[0].click();", btn)
            return True
        except Exception:
            return False
        
    def feedback_message_click(self):
        try:
            btn = self.wait.until(
                EC.presence_of_element_located(self.FEEDBACK_MESSAGE_BUTTON)
            )
            # 버튼이 가려져 있어도 강제로 보이게 스크롤
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
            # JS 클릭 (가려져 있어도 클릭 됨)
            self.driver.execute_script("arguments[0].click();", btn)
            return True
        except Exception:
            return False
        
    def feedback_text_submit(self,text):
        try: 
            feedback_textarea = self.wait.until(EC.visibility_of_element_located(self.FEEDBACK_CONTENT))
            feedback_textarea.clear()
            feedback_textarea.send_keys(text)
            
            self.wait.until(
                EC.element_to_be_clickable(self.SUBMIT_FEEDBACK_BUTTON)
            ).click()
            return True
        except TimeoutException:
            return False
        
    def feedback_text_change(self,text, timeout: int = 100):
        try: 
            self.feedback_message_click()
            feedback_textarea = self.wait.until(
                EC.visibility_of_element_located(self.FEEDBACK_CONTENT)
            )
            
            # 3) "초기값 로딩"이 끝났다고 볼 수 있는 조건까지 기다리기
            #     - 예: 값이 빈 문자열이 아닐 때까지
            WebDriverWait(self.driver, timeout).until(
            lambda d: feedback_textarea.get_attribute("value") is not None
                      and feedback_textarea.get_attribute("value") != ""
                      )
        
            current_text = feedback_textarea.get_attribute("value")
            print("현재 텍스트 :", current_text)
            
            # 로딩 끝난 상태에서 수정
            feedback_textarea.clear()
            feedback_textarea.send_keys(text)
            
            self.wait.until(
                EC.element_to_be_clickable(self.SUBMIT_FEEDBACK_BUTTON)
            ).click()
            
            # 변경 후 원래 메세지와 내용이 다른지 확인
            feedback_textarea = self.wait.until(
                EC.visibility_of_element_located(self.FEEDBACK_CONTENT)
            )
            change_text = feedback_textarea.get_attribute("value")
            return current_text != change_text
        
        except Exception as e:
            print("feedback_text_change 실패:", repr(e))
            return False
        
    def feedback_change(self):
        try: 
            self.negative_feedback_click()
            
            self.wait.until(
                EC.element_to_be_clickable(self.SUBMIT_FEEDBACK_BUTTON)
            ).click()
            
            return True
        except TimeoutException:
            return False
        
    def question_text(self):
        return self.wait.until(EC.visibility_of_element_located(self.QUESTION_TEXT)).text.strip()
        
    def click_edit_button(self):
        try:
            # 상위 group div 먼저 hover
            group_div = self.wait.until(
                EC.presence_of_element_located(self.EDIT_BUTTON)
            )
            ActionChains(self.driver).move_to_element(group_div).perform()

            # hover 시 visible 되는 버튼 클릭
            button = self.wait.until(
                EC.element_to_be_clickable(self.EDIT_BUTTON)
            )
            button.click()
            return True
        except TimeoutException:
            return False
        
    def edit_question(self):
        try:
            edit_textarea = self.wait.until(EC.visibility_of_element_located(self.EDIT_QUESTION))
            edit_textarea.clear()
            edit_textarea.send_keys("MBTI가 유행하게 된 이유 설명해줘")
            
            self.wait.until(EC.visibility_of_element_located(self.EDIT_CONFIRM_BUTTON)).click()
            return True
        except TimeoutException:
            return False
        
    def edit_cancle_question(self):
        try:
            edit_textarea = self.wait.until(EC.visibility_of_element_located(self.EDIT_QUESTION))
            edit_textarea.clear()
            edit_textarea.send_keys("MBTI가 유행하게 된 이유 설명해줘")
            
            self.wait.until(EC.visibility_of_element_located(self.EDIT_CANCLE_BUTTON)).click()
            return self.question_text()
        except TimeoutException:
            return False
