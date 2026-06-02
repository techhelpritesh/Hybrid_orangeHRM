from POM.loginpage import LoginPage
import pytest
from time import sleep
from Generic.verify_title import verify_title
from Generic.verify_url import verify_url
from Utilities.XLUtils import *
path = '../ExcelFiles/Orange_HRM.xlsx'
data = read_data(path,"datas")



@pytest.mark.parametrize("un,pwd,url",data)
def test_TC1(setup,un,pwd,url):
    driver = setup
    login = LoginPage(driver)
    login.username_text_field(un)
    sleep(2)
    login.password_text_field(pwd)
    sleep(2)
    login.login_btn()
    sleep(2)
    verify_url(driver,url)


