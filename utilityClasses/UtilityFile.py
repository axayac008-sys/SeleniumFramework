import configparser
import logging
import time
from datetime import datetime

import openpyxl

from pageClasses.Login import SwagLabLoginPage


class CommonFunction:

    #Author Name: Sanjay
    # This method is used to capture the screenshot of the current page and save it in the Screenshots folder with the test name and current date & time.
    @staticmethod
    def captureSS(driver, test_name):
        # Current date & time
        current_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        # Screenshot file name
        screenshot_path = f".\\Screenshots\\{test_name}_{current_time}.png"

        driver.save_screenshot(screenshot_path)


    @staticmethod
    def getAppCred(key):
        config=configparser.RawConfigParser()
        config.read(".\\ConfigurationFiles\\configure.ini")
        value=config.get("App_Credentials",key)
        return value


    @staticmethod
    def loggen():
        # Generate filename with current date & time -> convert to string
        current_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        log_filename = f".\\Logs\\SwagLabLogs_{current_time}.log"

        # The f stands for formatted string literal (also called an f-string)

        logging.basicConfig(filename=log_filename,
                format='%(asctime)s: %(levelname)s: %(message)s',
                datefmt="%Y-%m-%d %H:%M:%S",
                force=True)

        logger = logging.getLogger()
        logger.setLevel(logging.INFO)
        return logger

    @staticmethod
    def getDataFromExcel(rowIndex, colIndex):
        workbook = openpyxl.load_workbook("C:\\Users\\good day\\PycharmProjects\\PythonProject2\\TestData\\SwagLag1.xlsx")
        sheet = workbook['Sheet1']

        cellValue = sheet.cell(rowIndex, colIndex).value
        return cellValue

    @staticmethod
    def loginToApp(driver):
        loginObj = SwagLabLoginPage(driver)

        loginObj.enterun(CommonFunction.getAppCred("username"))
        time.sleep(2)

        loginObj.enterpwd(CommonFunction.getAppCred("password"))
        time.sleep(2)

        loginObj.clklgbtn()
        time.sleep(2)

