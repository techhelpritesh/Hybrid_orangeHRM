

from datetime import datetime
path = "../Defects"
def screenshot(driver):
    time_stamp = datetime.now().strftime("%d-%m-%Y %H-%M-%S")
    driver.save_screenshot(f"{path}/{time_stamp}.png")
