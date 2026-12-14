import logging
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from config.settings import HEADLESS

@pytest.fixture(scope="function")
def driver():
    options = Options()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-notifications")
    logging.basicConfig(
        filename="automation.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()
