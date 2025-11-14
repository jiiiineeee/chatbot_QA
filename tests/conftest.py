import platform
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    options = Options()

    os_name = platform.system()
    print("[DEBUG] platform.system():", os_name)

    # macOS or Windows (개발자 로컬 환경)
    if os_name in ["Windows", "Darwin"]:
        options.add_argument("--start-maximized")
        service = ChromeService()
        print(f"[INFO] Local 환경 감지 ({os_name}) → ChromeDriver 자동 설정")

    # Jenkins(Linux) 환경
    else:
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
        service = ChromeService(executable_path="/usr/bin/chromedriver")
        print("[INFO] Jenkins/Linux 환경 감지 → headless 모드 적용")

    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()
