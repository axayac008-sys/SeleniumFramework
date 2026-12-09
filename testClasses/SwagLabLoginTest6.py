import time

import pytest

from pageClasses.Login import SwagLabLoginPage
from pageClasses.Home import SwagLabHomePage
from utilityClasses.UtilityFile import CommonFunction


class Test_SwagLabLogin:
    logger = CommonFunction.loggen()

    @pytest.mark.sanity
    def test_TC1_loginWithValidData(self,setup,request):
        driver=setup


        SLP=SwagLabLoginPage(driver)
        SLP.enterun(CommonFunction.getAppCred("username"))
        self.logger.info("Username entered")
        time.sleep(2)
        SLP.enterpwd(CommonFunction.getAppCred("password"))
        self.logger.info("Password entered")
        time.sleep(2)
        SLP.clklgbtn()
        self.logger.info("Clicked on login button")
        time.sleep(2)

        SLH=SwagLabHomePage(driver)
        atxt=SLH.dplgtxt()
        etxt="Products"
        if atxt==etxt:
            self.logger.info("Login successful")
            assert True
        else:
            self.logger.info("Incorrect credentials")
            CommonFunction.captureSS(driver,request.node.name)
            assert False
        time.sleep(2)
        driver.quit()

    @pytest.mark.sanity
    def test_TC2_loginWithInvalidData(self,setup,request):
        driver=setup

        loginobj=SwagLabLoginPage(driver)
        loginobj.enterun(CommonFunction.getAppCred("invalidUsername"))
        self.logger.info("Username entered")
        time.sleep(2)
        loginobj.enterpwd(CommonFunction.getAppCred("invalidPassword"))
        self.logger.info("Password entered")
        time.sleep(2)
        loginobj.clklgbtn()
        self.logger.info("Clicked on login button")
        time.sleep(2)

        actxt=loginobj.geterrortxt()
        extxt="Epic sadface: Username and password do not match any user in this service"

        if actxt==extxt:
            self.logger.info("Enter correct details")
            assert True
        else:
            self.logger.info("Details are correct")
            CommonFunction.captureSS(driver,request.node.name)
            assert False
        time.sleep(2)
        driver.quit()

    @pytest.mark.regression
    def test_TC3_loginWithValidData1(self,setup,request):
        driver=setup


        SLP=SwagLabLoginPage(driver)
        SLP.enterun(CommonFunction.getAppCred("username"))
        self.logger.info("Username entered")
        time.sleep(2)
        SLP.enterpwd(CommonFunction.getAppCred("password"))
        self.logger.info("Password entered")
        time.sleep(2)
        SLP.clklgbtn()
        self.logger.info("Clicked on login button")
        time.sleep(2)

        SLH=SwagLabHomePage(driver)
        atxt=SLH.dplgtxt()
        etxt="Products"
        if atxt==etxt:
            self.logger.info("Login successful")
            assert True
        else:
            self.logger.info("Incorrect credentials")
            CommonFunction.captureSS(driver,request.node.name)
            assert False
        time.sleep(2)
        driver.quit()

    @pytest.mark.smoke
    def test_TC4_loginWithValidData2(self,setup,request):
        driver=setup

        SLP=SwagLabLoginPage(driver)
        SLP.enterun(CommonFunction.getAppCred("username"))
        self.logger.info("Username entered")
        time.sleep(2)
        SLP.enterpwd(CommonFunction.getAppCred("password"))
        self.logger.info("Password entered")
        time.sleep(2)
        SLP.clklgbtn()
        self.logger.info("Clicked on login button")
        time.sleep(2)

        SLH=SwagLabHomePage(driver)
        atxt=SLH.dplgtxt()
        etxt="Products"
        if atxt==etxt:
            self.logger.info("Login successful")
            assert True
        else:
            self.logger.info("Incorrect credentials")
            CommonFunction.captureSS(driver,request.node.name)
            assert False
        time.sleep(2)
        driver.quit()

    @pytest.mark.functional
    def test_TC5_loginWithInvalidData3(self,setup,request):
        driver=setup

        loginobj=SwagLabLoginPage(driver)
        loginobj.enterun(CommonFunction.getAppCred("invalidUsername"))
        self.logger.info("Username entered")
        time.sleep(2)
        loginobj.enterpwd(CommonFunction.getAppCred("invalidPassword"))
        self.logger.info("Password entered")
        time.sleep(2)
        loginobj.clklgbtn()
        self.logger.info("Clicked on login button")
        time.sleep(2)

        actxt=loginobj.geterrortxt()
        extxt="Epic sadface: Username and password do not match any user in this service"

        if actxt==extxt:
            self.logger.info("Enter correct details")
            assert True
        else:
            self.logger.info("Details are correct")
            CommonFunction.captureSS(driver,request.node.name)
            assert False
        time.sleep(2)
        driver.quit()