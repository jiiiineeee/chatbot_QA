import pytest
import allure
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
    
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # setup / call / teardown 어느 단계에서든 실패하면 스크린샷 첨부
    outcome = yield
    result = outcome.get_result()

    # 실패한 단계에서 driver 가져오기
    if result.failed:
        driver = item.funcargs.get("driver", None)

        if driver:
            # 스크린샷 첨부
            allure.attach(
                driver.get_screenshot_as_png(),
                name=f"screenshot_{result.when}",
                attachment_type=allure.attachment_type.PNG
            )
