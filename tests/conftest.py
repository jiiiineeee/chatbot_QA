import pytest
#from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService


# 로컬용 driver

# @pytest.fixture
# def driver():
#     options = webdriver.ChromeOptions()
#     options.add_argument("--window-size=1920,1080")
#     # options.add_argument("--headless")
#     driver = webdriver.Chrome(options=options)
#     driver.implicitly_wait(5)
#     yield driver
#     driver.quit()


# jenkins driver

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    # Jenkins 컨테이너용 headless & 안정 플래그
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    
    # 🔽 추가 (chromium, chromedriver 직접 지정)
    service = ChromeService(executable_path="/usr/bin/chromedriver")
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()

