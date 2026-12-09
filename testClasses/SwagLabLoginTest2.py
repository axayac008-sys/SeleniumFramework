import time

from pageClasses.Login import SwagLabLoginPage
from pageClasses.Home import SwagLabHomePage
from utilityClasses.UtilityFile import CommonFunction


class Test_SwagLabLogin:

    def test_TC1_loginWithValidData(self,setup):
        driver=setup

        SLP=SwagLabLoginPage(driver)
        SLP.enterun("standard_user")
        time.sleep(2)
        SLP.enterpwd("secret_sauce")
        time.sleep(2)
        SLP.clklgbtn()
        time.sleep(2)

        SLH=SwagLabHomePage(driver)
        atxt=SLH.dplgtxt()
        etxt="Productss"
        if atxt==etxt:
            print("Login successful")
            assert True
        else:
            print("Login un-successful")
            CommonFunction.captureSS(driver,"test_TC1_loginWithValidData")
            assert False
        time.sleep(2)
        driver.quit()


    def test_TC2_loginWithInvalidData(self,setup):
        driver=setup

        loginobj=SwagLabLoginPage(driver)
        loginobj.enterun("abc")
        time.sleep(2)
        loginobj.enterpwd("ssecret_sauce")
        time.sleep(2)
        loginobj.clklgbtn()
        time.sleep(2)

        actxt=loginobj.geterrortxt()
        extxt="Epic sadface: Username and password do not match any user in this service"

        if actxt==extxt:
            print("Enter correct details")
            assert True
        else:
            print("Details are correct")
            CommonFunction.captureSS(driver,"test_TC2_loginWithInvalidData")
            assert False
        time.sleep(2)
        driver.quit()

