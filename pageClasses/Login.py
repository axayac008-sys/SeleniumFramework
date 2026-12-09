from selenium.webdriver.common.by import By


class SwagLabLoginPage:

    __UN="//input[@id='user-name']"
    __PWD="//input[@id='password']"
    __LoginBtn="//input[@id='login-button']"
    __Errortxt="//h3[text()='Epic sadface: Username and password do not match any user in this service']"


    def __init__(self,driver):
        self.driver=driver

    def enterun(self,unval):
        self.driver.find_element(By.XPATH,self.__UN).send_keys(unval)

    def enterpwd(self,pwdval):
        self.driver.find_element(By.XPATH,self.__PWD).send_keys(pwdval)

    def clklgbtn(self):
        self.driver.find_element(By.XPATH,self.__LoginBtn).click()

    def geterrortxt(self):
        txt=self.driver.find_element(By.XPATH,self.__Errortxt).text
        return txt

    def currenturl(self):
        url=self.driver.current_url
        return url



