import os
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException
from src.pages.base_page import BasePage
from src.utils.helpers import scroll_and_js_click

class NewChatPage(BasePage):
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
    
    POSITIVE_FEEDBACK_BUTTON = (By.CSS_SELECTOR, "button[class*='positive-feedback']")
    NEGATIVE_FEEDBACK_BUTTON = (By.CSS_SELECTOR, "button[class*='negative-feedback']")
    FEEDBACK_MESSAGE_BUTTON = (By.XPATH, "//button[contains(@class,'negative-feedback')]/following-sibling::button")
    SUBMIT_FEEDBACK_BUTTON = (By.CSS_SELECTOR, "button#submit-feedback")
    FEEDBACK_CONTENT = (By.CSS_SELECTOR, 'textarea[placeholder="Your feedback..."]')
    
    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 10)
        # 항상 루트 기준으로 파일 경로를 계산하도록 안전하게 작성
        self.base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.assets_dir = os.path.join(self.base_dir, "resources", "assets")
        
    def click_plus_button(self):
        try:
            btn = self.wait.until(EC.element_to_be_clickable(self.PLUS_SVG))
            btn = btn.find_element(*self.PLUS_BUTTON)
            btn.click()
        except Exception as e:
            self.handle_exception(e, "플러스 버튼 클릭")
        
    def click_menu(self, menu):
        xpath = f"//span[text()='{menu}']/ancestor::div[1]"
        self.click((By.XPATH, xpath),"질문 메뉴")
        
    def enter_message(self,text):
        self.send_keys(self.MESSAGE_INPUT, text, "메시지 입력")
        
    def click_chat_submit(self):
        self.click(self.CHAT_SUBMIT_BUTTON,"채팅 전송버튼")
        
    def get_modal_text(self, timeout: int = 60):
        try:
            elem = self.wait_visible(self.MODAL_TEXT, "모달 요소", timeout)
            text = elem.text.strip()
            return text
        except Exception as e:
            self.handle_exception(e, "modal text 요소 찾기")
        
    def wait_for_response(self, timeout: int = 150):
        try:
            def last_answer_has_text(driver):
                elements = driver.find_elements(*self.ANSWER)
                if not elements:
                    return False
                
                try:
                    text = elements[-1].text.strip()
                    return text if len(text) > 0 else False
                except:
                    return False  # stale 또는 기타 오류 시, 다시 기다림

            # 마지막 ANSWER에 텍스트가 생길 때까지 대기
            answer = WebDriverWait(self.driver, timeout).until(last_answer_has_text)
            return answer
        except Exception as e:
            self.handle_exception(e, "text 요소 찾기")
        
    def scroll_down_if_exist(self):
        # 화면에 스크롤 버튼이 있으면 클릭해서 아래로 내림
        try:
            self.click(self.SCROLL_DOWN_BUTTON,"최근 메세지로 이동 버튼")
            
            # 스크롤 이후 요소가 갱신되었는지 체크
            self.wait.until_not(
                EC.presence_of_element_located(self.SCROLL_DOWN_BUTTON)
            )
            return True
        except Exception as e:
            self.handle_exception(e, "최신 답변창으로 이동하기")
        
    # ✅퀴즈생성
           
    def create_quiz_response(self, timeout: int = 60):
        try:
            self.scroll_and_js_click(self.QUIZ_GENERATION, "퀴즈 생성 버튼")
            self.find(self.QUIZ_CREATE, "퀴즈 생성 요소", timeout)
            return True
        except Exception as e:
            self.handle_exception(e, "퀴즈 생성 완료 요소를 찾기")
        
    # ✅PPT생성
           
    def create_ppt_response(self, timeout: int = 60):
        try:
            self.scroll_and_js_click(self.PPT_CREATE, "PPT 생성 버튼")
        # 생성문구 확인
            answer = self.wait_visible((By.CSS_SELECTOR, "p.css-cyazl7"),"생성 문구", timeout)
            return answer.text
        except Exception as e:
            self.handle_exception(e, "PPT 생성 문구 찾기")
            
    # ✅파일 업로드
    
    def upload_file(self,filename):
        file_path = os.path.join(self.assets_dir, filename)
        file_path = os.path.abspath(file_path)

        # 파일인지 정확히 확인 (디렉토리면 안 됨)
        if not os.path.isfile(file_path):
            raise FileNotFoundError(f"업로드할 파일을 찾을 수 없습니다: {file_path}")
            
         # 최대 3번까지 재시도
        for attempt in range(3):
            try:
                file_input = self.find(self.FILE_INPUT, "파일 업로드 요소")
                file_input.send_keys(file_path)
                return True

            except StaleElementReferenceException:
                if attempt == 2:
                    raise StaleElementReferenceException("파일 업로드 실패: stale element 3회 발생")
        
    def multi_upload_files(self):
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

        file_list = [os.path.join(self.assets_dir, name) for name in file_names]
        
        # 존재하는 파일만 필터링
        valid_files = [path for path in file_list if os.path.exists(path)]
        if not valid_files:
            raise FileNotFoundError(f"업로드할 파일을 찾을 수 없습니다: {valid_files}")
        
        files_str = "\n".join(valid_files)

        # 최대 3번까지 재시도
        for attempt in range(3):
            try:
                file_input = self.wait.until(
                    EC.element_to_be_clickable(self.FILE_INPUT)
                )
                file_input.send_keys(files_str)
                return True
            except StaleElementReferenceException:
                if attempt == 2:
                    raise StaleElementReferenceException("파일 멀티 업로드 실패: stale element 3회 발생")
        
    # ✅이미지 생성
        
    def img_make_wait_for_response(self, timeout: int = 120):
        try: 
            self.find(self.IMG_CHECK, "이미지 요소", timeout)
            return True
        except Exception as e:
            self.handle_exception(e, "이미지 요소 찾기")
        
    def img_make_filter_wait_for_response(self):
        try:
            # 이미지가 생성되지 않아야함
            self.wait.until(EC.presence_of_element_located(self.IMG_CHECK))
            return False
        except Exception:
            return True
        
    # ✅심층 조사
        
    def check_deep_search_response(self):
        try:
            subject_input = self.wait_visible(self.DEEP_RESEARCH_SUBJECT, "심층 조사 주제")
            subject_value = subject_input.get_attribute("value").strip()
            content_input = self.wait_visible(self.DEEP_RESEARCH_CONTENT, "심층 조사 지시사항")
            content_value = content_input.get_attribute("value").strip()
            return subject_value and content_value
        except Exception as e:
            self.handle_exception(e, "심층 조사 주제, 지시사항 text 존재")
        
    def check_deep_search_running(self):
        self.js_click(self.DEEP_RESEARCH_BUTTON, "심층 조사 시작 버튼(JS 강제 클릭)")
        try:
            self.wait_visible(self.DEEP_RESEARCH_RUNNING, "심층 조사 지시사항")
            return True
        except Exception as e:
            self.handle_exception(e, "실행중 문구 뜨기")
        
    def check_deep_search_cancle_running(self):
        self.click(self.DEEP_RESTART_CANCLE_BUTTON,"심층 조사 취소 버튼")
        try:
            self.wait_visible(self.CANCELLED_RUNNING, "취소됨 문구")
            return True
        except Exception as e:
            self.handle_exception(e, "취소됨 문구 뜨기")
        
    # ✅구글 검색
    
    def check_google_search_using(self):
        try:
            self.wait_visible(self.GOOGLE_SEARCH_USING, "구글 검색 사용중 문구").text.strip()
            return True
        except Exception as e:
            self.handle_exception(e, "구글 검색 사용중 문구 뜨기")
        
    # ✅채팅 기본 기능
    
    def check_chat_history(self):
        try:
            self.click(self.CHAT_HISTORY,"채팅 목록 중 최신 대화")
            return True
        except Exception as e:
            self.handle_exception(e, "최신 대화 목록으로 이동")
        
    def positive_feedback_click(self):
        try: 
            self.scroll_and_js_click(self.POSITIVE_FEEDBACK_BUTTON,"좋아요 버튼")
            return True
        except Exception as e:
            self.handle_exception(e, "좋아요 버튼 클릭")
        
    def negative_feedback_click(self):
        try:
            self.scroll_and_js_click(self.NEGATIVE_FEEDBACK_BUTTON, "싫어요 버튼")
            return True
        except Exception as e:
            self.handle_exception(e, "싫어요 버튼 클릭")
        
    def feedback_message_click(self):
        try:
            self.scroll_and_js_click(self.FEEDBACK_MESSAGE_BUTTON, "피드백 메시지 버튼 클릭")
            return True
        except Exception as e:
            self.handle_exception(e, "피드백 메세지 버튼 클릭")
        
    def feedback_text_submit(self,text):
        try: 
            self.send_keys(self.FEEDBACK_CONTENT, text, "피드백 입력")
            self.click(self.SUBMIT_FEEDBACK_BUTTON,"피드백 제출")
            return True
        except Exception as e:
            self.handle_exception(e, "피드백 입력, 제출")
        
    def feedback_text_change(self,text, timeout: int = 100):
        try: 
            self.feedback_message_click()
            feedback_textarea = self.wait_visible(self.FEEDBACK_CONTENT, "피드백 내용", timeout)
            
            # "초기값 로딩"이 끝났다고 볼 수 있는 조건까지 기다리기
            #     - 예: 값이 빈 문자열이 아닐 때까지
            WebDriverWait(self.driver, timeout).until(
            lambda d: feedback_textarea.get_attribute("value") is not None
                      and feedback_textarea.get_attribute("value") != ""
                      )
            
            current_text = feedback_textarea.get_attribute("value")
            
            # 로딩 끝난 상태에서 수정
            feedback_textarea.clear()
            feedback_textarea.send_keys(text)
            
            self.click(self.SUBMIT_FEEDBACK_BUTTON,"피드백 제출")
            
            # 변경 후 원래 메세지와 내용이 다른지 확인
            feedback_textarea = self.wait_visible(self.FEEDBACK_CONTENT, "피드백 내용", timeout)
            change_text = feedback_textarea.get_attribute("value")
            return current_text != change_text
        except Exception as e:
            self.handle_exception(e, "피드백 메세지가 변경됨")
        
    def feedback_change(self):
        try: 
            self.negative_feedback_click()
            self.click(self.SUBMIT_FEEDBACK_BUTTON,"피드백 제출")
            return True
        except Exception as e:
            self.handle_exception(e, "피드백 작성")
        
    def question_text(self):
        return self.wait_visible(self.QUESTION_TEXT, "질문").text.strip()

    def click_edit_button(self):
        try:
            # 상위 group div 먼저 hover
            group_div = self.find(self.EDIT_BUTTON,"질문 수정 버튼")
            ActionChains(self.driver).move_to_element(group_div).perform()

            # hover 시 visible 되는 버튼 클릭
            self.scroll_and_js_click(self.EDIT_BUTTON, "질문 수정 버튼")
            return True
        except Exception as e:
            self.handle_exception(e, "질문 수정 버튼 클릭")
        
    def edit_question(self):
        try:
            self.send_keys(self.EDIT_QUESTION, "MBTI가 유행하게 된 이유 설명해줘", "수정된 질문 입력")
            self.click(self.EDIT_CONFIRM_BUTTON,"메세지 수정")
            return True
        except Exception as e:
            self.handle_exception(e, "메세지 수정")
        
    def edit_cancle_question(self):
        try:
            self.send_keys(self.EDIT_QUESTION, "MBTI가 유행하게 된 이유 설명해줘", "수정된 질문 입력")
            self.click(self.EDIT_CANCLE_BUTTON,"메세지 수정 취소")
            return self.question_text()
        except Exception as e:
            self.handle_exception(e, "메세지 수정 취소")
