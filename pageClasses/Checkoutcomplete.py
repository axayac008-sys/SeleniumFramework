from selenium.webdriver.common.by import By


class SwagLabCheckoutcomplete:

    # Locators
    __Checkouttxt = "//h2[text()='Thank you for your order!']"


    # Constructor
    def __init__(self, driver):
        self.driver = driver

    def getcheckouttxt(self):
        txt=self.driver.find_element(By.XPATH, self.__Checkouttxt).text
        return txt

