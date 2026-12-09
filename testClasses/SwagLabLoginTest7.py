import time

from pageClasses.Login import SwagLabLoginPage
from pageClasses.Home import SwagLabHomePage
from utilityClasses.UtilityFile import CommonFunction


class Test_SwagLabLogin:
    logger = CommonFunction.loggen()

    def test_TC3_veirfyProductName(self,setup,request):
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
        etxt=CommonFunction.getDataFromExcel(1,1)
        print("atxt",atxt)
        print("etxt",etxt)

        if atxt==etxt:
            self.logger.info("Login successful")
            assert True
        else:
            self.logger.info("Incorrect credentials")
            CommonFunction.captureSS(driver,request.node.name)
            assert False
        time.sleep(2)
        driver.quit()


    def test_TC4_veirfyProductSize(self,setup,request):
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
        extxt=CommonFunction.getDataFromExcel(2,1)
        print("atxt", actxt)
        print("etxt", extxt)

        if actxt==extxt:
            self.logger.info("Enter correct details")
            assert True
        else:
            self.logger.info("Details are correct")
            CommonFunction.captureSS(driver,request.node.name)
            assert False
        time.sleep(2)
        driver.quit()



