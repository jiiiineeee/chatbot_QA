import pytest
#from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager  
from webdriver_manager.core.utils import ChromeType

# @pytest.fixture(scope='session', autouse=True)
# def load_env():
#     load_dotenv()

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--headless=new")          # GUI 없는 Jenkins용
    options.add_argument("--no-sandbox")            # root 권한 방지
    options.add_argument("--disable-dev-shm-usage") # 메모리 공유 이슈 방지

    service = Service(ChromeDriverManager(chrome_type=ChromeType.CHROMIUM).install())
    driver = webdriver.Chrome(service=service, options=options)

    driver.implicitly_wait(5)
    yield driver
    driver.quit()

