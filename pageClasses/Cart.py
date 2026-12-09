from selenium.webdriver.common.by import By


class SwagLabCartPage:

    # Locators
    __allCartProductNames ="//div[@class='inventory_item_name']"
    __clickoncheckoutbtn ="//button[@id='checkout']"


    # Constructor
    def __init__(self, driver):
        self.driver = driver

    # Methods
    def getAllCartProductNames(self):
        allProductAddress = self.driver.find_elements(By.XPATH, self.__allCartProductNames)

        productNames = []

        for eachProductAddress in allProductAddress:
            productNames.append(eachProductAddress.text)

        return productNames

    def clickoncheckoutbutton(self):
        self.driver.find_element(By.XPATH,self.__clickoncheckoutbtn).click()