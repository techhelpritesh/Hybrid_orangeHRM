from Generic.screenshot import screenshot
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from Utilities.XLUtils import *

def verify_title(driver,title):
    wait = WebDriverWait(driver,10)
    wait.until(EC.title_is(title))
    assert driver.title == title,screenshot(driver)
    print("Verification Done")

