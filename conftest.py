import pytest
from selenium import webdriver
from data.data import URLS

@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Firefox()
    driver.get(URLS.MAIN_PAGE)
    driver.maximize_window()
    yield driver
    driver.quit()  