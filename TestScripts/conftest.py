
from selenium.webdriver import Chrome,ChromeOptions
import pytest
from Generic.verify_title import verify_title

base_url = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
homepage_title = 'OrangeHRM'
@pytest.fixture
def setup():
    opts = ChromeOptions()
    opts.add_experimental_option("detach",True)
    driver = Chrome(opts)
    driver.get(base_url)
    driver.maximize_window()
    verify_title(driver,homepage_title)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()