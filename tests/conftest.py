import platform
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture
def driver():
    options = Options()

    os_name = platform.system()
    print("[DEBUG] platform.system():", os_name)

    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--no-sandbox")

    if os_name in ["Windows", "Darwin"]:
        options.add_argument("--start-maximized")
        print(f"[INFO] Local 환경 감지 ({os_name}) → webdriver_manager 사용")

    else:
        options.add_argument("--headless=new")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
        print("[INFO] Jenkins/Linux 환경 감지 → headless 모드 적용")

    service = Service(ChromeDriverManager().install())

    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()
