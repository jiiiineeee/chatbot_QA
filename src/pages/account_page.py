import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

class Accountpage:
    URL = "https://qatrack.elice.io/ai-helpy-chat/agent"

    PROFILE = (By.CLASS_NAME,"MuiAvatar-img css-1hy9t21")


def __init__(self, driver):
    self.driver = driver

def load(self):
    self.driver.get(self.URL)