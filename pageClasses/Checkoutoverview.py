from selenium.webdriver.common.by import By


class SwagLabCheckoutoverview:

    # Locators
    __Finishbtn = "//button[@id='finish']"


    # Constructor
    def __init__(self, driver):
        self.driver = driver

    def clickOnfinishbtn(self):
        self.driver.find_element(By.XPATH, self.__Finishbtn).click()

