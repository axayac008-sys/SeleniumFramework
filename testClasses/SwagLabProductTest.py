import time

import pytest

import pageClasses
from pageClasses.Checkoutcomplete import SwagLabCheckoutcomplete
from pageClasses.Checkoutinfo import SwagLabCheckoutInfo
from pageClasses.Checkoutoverview import SwagLabCheckoutoverview
from pageClasses.Home import SwagLabHomePage
from pageClasses.Login import SwagLabLoginPage
from utilityClasses.UtilityFile import CommonFunction
from pageClasses.Cart import SwagLabCartPage


class Test_SwagLabProduct:

    logger=CommonFunction.loggen()

    # def test_TC3_veirfyProductName(self,setup,request):
    #     driver=setup
    #
    #     slp = SwagLabLoginPage(driver)
    #     slp.enterun(CommonFunction.getAppCred("username"))
    #     self.logger.info("Username entered")
    #     time.sleep(2)
    #     slp.enterpwd(CommonFunction.getAppCred("password"))
    #     self.logger.info("Password entered")
    #     time.sleep(2)
    #     slp.clklgbtn()
    #     self.logger.info("Clicked on login button")
    #     time.sleep(2)
    #
    #     homeObj = SwagLabHomePage(driver)
    #     actProductName=homeObj.getBackpackProductName()
    #     expProductName=CommonFunction.getDataFromExcel(3,1)
    #     if actProductName==expProductName:
    #         self.logger.info("--Act & Exp Product name match--")
    #         assert True
    #     else:
    #         self.logger.info("--Act & Exp Product name mismatch--")
    #         CommonFunction.captureSS(driver, request.node.name)
    #         assert False
    #
    #     time.sleep(2)
    #     driver.quit()
    #
    # def test_TC4_veirfyProductSize(self, setup, request):
    #     driver = setup
    #
    #     SLP = SwagLabLoginPage(driver)
    #     SLP.enterun(CommonFunction.getAppCred("username"))
    #     self.logger.info("Username entered")
    #     time.sleep(2)
    #     SLP.enterpwd(CommonFunction.getAppCred("password"))
    #     self.logger.info("Password entered")
    #     time.sleep(2)
    #     SLP.clklgbtn()
    #     self.logger.info("Clicked on login button")
    #     time.sleep(2)
    #
    #     homeobj = SwagLabHomePage(driver)
    #     actProductSize=homeobj.getAllProductSize()
    #     expProductSize=CommonFunction.getDataFromExcel(4,1)
    #     if actProductSize==expProductSize:
    #         self.logger.info("--Act & Exp Product size match--")
    #         assert True
    #     else:
    #         self.logger.info("--Act & Exp Product size mismatch--")
    #         self.logger.info("--Act Result--"+str(actProductSize))
    #         self.logger.info("--Exp Result--"+str(expProductSize))
    #         CommonFunction.captureSS(driver, request.node.name)
    #         assert False

    # def test_TC5_veirfyProductPrice(self, setup, request):
    #     driver = setup
    #
    #     CommonFunction.loginToApp(driver)
    #     homeObj=SwagLabHomePage(driver)
    #     actPrice = float(str(homeObj.getBackpackProductPrice()).replace("$", "").strip())
    #     expPrice = float(str(CommonFunction.getDataFromExcel(5, 1)).replace("$", "").strip())
    #     if actPrice==expPrice:
    #         self.logger.info("--Act & Exp Product price match--")
    #         assert True
    #     else:
    #         self.logger.info("--Act & Exp Product price mismatch--")
    #         self.logger.info("--Act Result--" + str(actPrice))
    #         self.logger.info("--Exp Result--" + str(expPrice))
    #         CommonFunction.captureSS(driver, request.node.name)
    #         assert False

    # @pytest.mark.product
    # def test_TC6_veirfyTotalProductPrice(self, setup, request):
    #     driver = setup
    #
    #     CommonFunction.loginToApp(driver)
    #     homeObj = SwagLabHomePage(driver)
    #     actTotalPrice=homeObj.getAllProductPrice()
    #     expTotalPrice=float(CommonFunction.getDataFromExcel(6,1))
    #
    #     if actTotalPrice==expTotalPrice:
    #         self.logger.info("--Act & Exp Total Product price match--")
    #         assert True
    #     else:
    #         self.logger.info("--Act & Exp Total Product price mismatch--")
    #         self.logger.info("--Act Result--" + str(actTotalPrice))
    #         self.logger.info("--Exp Result--" + str(expTotalPrice))
    #         CommonFunction.captureSS(driver, request.node.name)
    #         assert False

    # def test_TC7_verifyAddtoCartbtn(self,setup,request):
    #     driver = setup
    #
    #     CommonFunction.loginToApp(driver)
    #     homeObj=SwagLabHomePage(driver)
    #     homeObj.clickOnBackpackAddToCart()
    #     self.logger.info("--Clicked on Add to cart button--")
    #     time.sleep(2)
    #     actbtntxt=homeObj.removefromCart()
    #     expbtntxt=CommonFunction.getDataFromExcel(7,1)
    #
    #     if actbtntxt==expbtntxt:
    #         self.logger.info("--Act & Exp Button text match--")
    #         assert True
    #     else:
    #         self.logger.info("--Act & Exp Button text mismatch--")
    #         self.logger.info("--Act Result--" + str(actbtntxt))
    #         self.logger.info("--Exp Result--" + str(expbtntxt))
    #         CommonFunction.captureSS(driver, request.node.name)
    #         assert False

    # def test_TC8_verifyAddtoCartbtn(self,setup,request):
    #     driver = setup
    #
    #     CommonFunction.loginToApp(driver)
    #     homeObj = SwagLabHomePage(driver)
    #     homeObj.clickOnBackpackAddToCart()
    #     self.logger.info("--Clicked on Backpack cart button--")
    #     time.sleep(2)
    #     homeObj.clickOnBikeLightAddToCart()
    #     self.logger.info("--Clicked on Bike-light cart button--")
    #     time.sleep(2)
    #     homeObj.clickOnBoltTshirtAddToCart()
    #     self.logger.info("--Clicked on tshirt cart button--")
    #     time.sleep(2)
    #     homeObj.clickOnCartBtn()
    #     self.logger.info("--Clicked on cart button--")
    #     time.sleep(3)
    #
    #     cartObj = SwagLabCartPage(driver)
    #     actProdName=cartObj.getAllCartProductNames()
    #     expProdName=[CommonFunction.getDataFromExcel(8, 1),
    #                  CommonFunction.getDataFromExcel(9, 1),
    #                  CommonFunction.getDataFromExcel(10, 1)]
    #     print("Actual Products:", actProdName)
    #     print("Expected Products:", expProdName)
    #     if sorted(actProdName) == sorted(expProdName):
    #         self.logger.info("--Act & Exp Cart Products match--")
    #         assert True
    #     else:
    #         self.logger.info("--Act & Exp Cart Products mismatch--")
    #         self.logger.info("--Act Result--" + str(actProdName))
    #         self.logger.info("--Exp Result--" + str(expProdName))
    #         CommonFunction.captureSS(driver, request.node.name)
    #         assert False

    def test_TC9_E2E_Flow(self, setup, request):
        driver=setup

        CommonFunction.loginToApp(driver)
        homeObj=SwagLabHomePage(driver)
        homeObj.clickOnBackpackAddToCart()
        time.sleep(1)
        homeObj.clickOnBikeLightAddToCart()
        time.sleep(1)
        homeObj.clickOnBoltTshirtAddToCart()
        time.sleep(1)
        homeObj.clickOnCartBtn()
        time.sleep(1)

        cart=SwagLabCartPage(driver)
        cart.clickoncheckoutbutton()
        time.sleep(1)

        Checkoutpage=SwagLabCheckoutInfo(driver)
        Checkoutpage.enterFirstname(CommonFunction.getDataFromExcel(11,1))
        time.sleep(2)
        Checkoutpage.enterLasttname(CommonFunction.getDataFromExcel(11,2))
        time.sleep(2)
        Checkoutpage.enterPostalcode(CommonFunction.getDataFromExcel(11,3))
        time.sleep(2)
        Checkoutpage.clickOncontinuebtn()
        time.sleep(2)

        Checkoutoverview=SwagLabCheckoutoverview(driver)
        Checkoutoverview.clickOnfinishbtn()

        Checkoutpage=SwagLabCheckoutcomplete(driver)
        Acttxt=Checkoutpage.getcheckouttxt()
        Exptxt=CommonFunction.getDataFromExcel(11,4)
        if Acttxt == Exptxt:
            self.logger.info("--Act & Exp Order placed msg match--")
            assert True
        else:
            self.logger.info("--Act & Exp Order placed msg mismatch--")
            self.logger.info("--Act Result--" + str(Acttxt))
            self.logger.info("--Exp Result--" + str(Exptxt))
            CommonFunction.captureSS(driver, request.node.name)
            assert False
















