import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys

class NewchatPage:
    PLUS_BUTTON = (By.CSS_SELECTOR, "button svg[data-testid='plusIcon']")
    CHAT_OPTION = (By.CSS_SELECTOR, "div.MuiPopover-paper.MuiMenu-paper")
    QUIZ_CREATE = (By.XPATH,"//div[@role='button' and .//span[text()='퀴즈 생성']]")
    TEXT_AREA = (By.CSS_SELECTOR, "div.MuiInputBase-root textarea.MuiInputBase-input")
    def __init__(self, driver):
        self.driver = driver
        
    def open_chat_menu(self):
        """+버튼 클릭해 chatbot option 열기"""
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.PLUS_BUTTON)
        ).click()
        # chatbot option 열릴 때까지 기다림
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.CHAT_OPTION)
        )
    
    def quiz_create(self):
        # 퀴즈생성 클릭
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.QUIZ_CREATE)
        ).click()
        
        textarea = WebDriverWait(self.driver, 10).until(
        EC.visibility_of_element_located(self.TEXT_AREA))
        textarea.clear()  # 기존 내용 지우기
        textarea.send_keys("난이도가 하 이고 주제가 공룡인 객관식 퀴즈와 주관식 퀴즈를 생성해주세요.")            
    
        
   
    
    
    