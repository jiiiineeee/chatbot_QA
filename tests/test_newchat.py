import pytest
from selenium import webdriver
from src.pages.newchat_page import NewchatPage
from src.utils.helpers import login
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
import time

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()
    
# 챗봇페이지 접근 함수
def go_to_newchat_page(driver):
    login(driver)
    page = NewchatPage(driver)
    time.sleep(3)
    return page

#TC-NEWCHAT-002
def test_newchat_001(driver):
    go_to_newchat_page(driver)
    page = NewchatPage(driver)
    page.open_chat_menu()
    time.sleep(3)
    page.quiz_create()
    time.sleep(3)



    
    
