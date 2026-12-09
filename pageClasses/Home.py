from selenium.webdriver.common.by import By


class SwagLabHomePage:

    __LGTXT="//span[text()='Products']"
    __BCM="//button[@id='react-burger-menu-btn']"
    __LGTBTN="//a[@data-test='logout-sidebar-link']"
    __LGTXT="//span[text()='Products']"

    __Prodname="(//div[@class='inventory_item_name '])[1]"
    __Allprod="//div[@class='inventory_item_name ']"
    __backPackProductPrice="(//div[@class='inventory_item_price'])[1]"
    __allProductPrice="//div[@class='inventory_item_price']"

    __backpackAddToCart = "(//button[@class='btn btn_primary btn_small btn_inventory '])[1]"
    __bikeLightAddToCart = "(//button[text()='Add to cart'])[2]"
    __boltTshirtAddToCart = "(//button[@class='btn btn_primary btn_small btn_inventory '])[3]"
    __cartBtn = "//a[@class='shopping_cart_link']"

    __removebtn="//button[@class='btn btn_secondary btn_small btn_inventory ']"

    def __init__(self,driver):
        self.driver=driver

    def dplgtxt(self):
        txt=self.driver.find_element(By.XPATH,self.__LGTXT).text
        return txt

    def clkbcm(self):
        self.driver.find_element(By.XPATH,self.__BCM).click()

    def clklgtbtn(self):
        self.driver.find_element(By.XPATH,self.__LGTBTN).click()

    def getBackpackProductName(self):
        actProductName=self.driver.find_element(By.XPATH,self.__Prodname).text
        return actProductName

    def getAllProductSize(self):
        allProductsAddress=self.driver.find_elements(By.XPATH,self.__Allprod).text
        productSize=(len(allProductsAddress))
        return productSize

    def getBackpackProductPrice(self):
        price=self.driver.find_element(By.XPATH,self.__backPackProductPrice).text
        return price

    def getAllProductPrice(self):
        allProductPriceAddress=self.driver.find_elements(By.XPATH,self.__allProductPrice)

        totalPrice = 0
        for eachProductPriceAddress in allProductPriceAddress:
            s1 = eachProductPriceAddress.text  # $29.99
            s1 = s1.replace("$", "").strip() # 29.99      remove $ sign from price
            s1 = float(s1)  # 29.99      convert string to float
            totalPrice = totalPrice + s1

        return totalPrice

    def clickOnBackpackAddToCart(self):
        self.driver.find_element(By.XPATH, self.__backpackAddToCart).click()

    def clickOnBikeLightAddToCart(self):
        self.driver.find_element(By.XPATH, self.__bikeLightAddToCart).click()

    def clickOnBoltTshirtAddToCart(self):
        self.driver.find_element(By.XPATH, self.__boltTshirtAddToCart).click()

    def clickOnCartBtn(self):
        self.driver.find_element(By.XPATH, self.__cartBtn).click()

    def removefromCart(self):
        removebtn=self.driver.find_element(By.XPATH,self.__removebtn).text
        return removebtn



