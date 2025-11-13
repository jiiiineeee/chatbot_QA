import pytest
#from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service as ChromeService

# @pytest.fixture(scope='session', autouse=True)
# def load_env():
#     load_dotenv()

@pytest.fixture
def driver():
    options = Options()
    # 서버 환경 필수 옵션
    options.add_argument("--headless=new")        
    options.add_argument("--no-sandbox")                
    options.add_argument("--disable-dev-shm-usage")     
    options.add_argument("--disable-gpu")             
    options.add_argument("--window-size=1920,1080")    

    #Jenkins 서버의 chromedriver 경로 지정
    service = ChromeService(executable_path="/usr/bin/chromedriver")
    driver = webdriver.Chrome(service=service, options=options)

    driver.implicitly_wait(5)
    yield driver
    driver.quit()
    