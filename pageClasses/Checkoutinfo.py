from selenium.webdriver.common.by import By


class SwagLabCheckoutInfo:

    # Locators
    __Firstname = "//input[@placeholder='First Name']"
    __Lastname = "//input[@placeholder='Last Name']"
    __Postalcode= "//input[@placeholder='Zip/Postal Code']"
    __Continuebtn = "//input[@id='continue']"


    # Constructor
    def __init__(self, driver):
        self.driver = driver

    def enterFirstname(self,fnValue):
        self.driver.find_element(By.XPATH,self.__Firstname).send_keys(fnValue)

    def enterLasttname(self,lnValue):
        self.driver.find_element(By.XPATH,self.__Lastname).send_keys(lnValue)

    def enterPostalcode(self,pcValue):
        self.driver.find_element(By.XPATH,self.__Postalcode).send_keys(pcValue)

    def clickOncontinuebtn(self):
        self.driver.find_element(By.XPATH, self.__Continuebtn).click()

