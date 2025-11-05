import time
from src.pages.account_page import AccountPage
from tests.test_login import login


def test_login_and_load(driver):
    login(driver)
    time.sleep(10)
    print("로그인 성공")
    
    account_page = AccountPage(driver)
    account_page.load()
    account_page.open_profile_account()
    
