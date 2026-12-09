import time

from selenium import webdriver
from pageClasses.Login import SwagLabLoginPage
from pageClasses.Home import SwagLabHomePage
from utilityClasses.UtilityFile import CommonFunction


class Test_SwagLabLogin:

    def test_TC1_loginWithValidData(self,setup,request):
        driver=setup

        Lgpg = SwagLabLoginPage(driver)
        Lgpg.enterun("standard_user")
        time.sleep(2)
        Lgpg.enterpwd("secret_sauce")
        time.sleep(2)
        Lgpg.clklgbtn()
        time.sleep(2)

        Hmpg = SwagLabHomePage(driver)
        actxt = Hmpg.dplgtxt()
        exptxt = "Productss"

        if actxt == exptxt:
            print("Log-in successful")
            assert True
        else:
            print("Log in unsuccessful")
            CommonFunction.captureSS(driver,request.node.name)
            assert False

        Hmpg.clkbcm()
        time.sleep(2)

        Hmpg.clklgtbtn()
        time.sleep(2)

        url = Lgpg.currenturl()
        eurl = "https://www.saucedemo.com/"

        if url == eurl:
            print("Logout successfull")
        else:
            print("Logout unsuccessfull")

        time.sleep(4)


