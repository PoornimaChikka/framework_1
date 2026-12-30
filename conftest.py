from selenium import webdriver import Chrome,ChromeOptions
o=ChromeOptions()
o.add.experimental_option("detach",True)
from time import sleep
import pytest
@pytest.fixture
def driver():
    driver = Chrome(o)
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")
    sleep(2)
    yield driver
    sleep(2)
    driver.quit()