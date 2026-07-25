import time
import pytest
from selenium import webdriver
from pageObjects.HomePage import HomePage
from pageObjects.MyAccountPage import MyAccountPage
from pageObjects.Login import Login
from testCases.conftest import setup
from utilities import XLUtils
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen
import os

class Test_Login_DDT():
    baseURL = ReadConfig.getApplicationURL()
    path=os.path.abspath(os.curdir)+"\\testData\\LoginData.xlsx"

    def test_login_ddt(self,setup):
        self.rows=XLUtils.getRowCount(self.path,'Sheet1')
        list_status=[]

        self.driver=setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()

        self.lp=Login(self.driver)
        self.ma=MyAccountPage(self.driver)

        for r in range(2, self.rows+1):
            # Crucial Fix: Ensure the browser is explicitly pointed to the login page on every iteration
            self.driver.get(self.baseURL)
            time.sleep(1) # Give the page a moment to render the fields cleanly
            self.uname=XLUtils.readData(self.path,"Sheet1",r,1)
            self.pwd=XLUtils.readData(self.path,"Sheet1",r,2)
            self.exp=XLUtils.readData(self.path,"Sheet1",r,3)
            self.lp.setUname(self.uname)
            self.lp.setPwd(self.pwd)
            self.lp.clickLogin()
            time.sleep(3)
            self.targetpage=self.lp.getconfirmationmssg()

            if self.exp=='Valid':
                if self.targetpage==True:
                    list_status.append('Pass')
                else:
                    list_status.append('Fail')
            elif self.exp=='Invalid':
                if self.targetpage==True:
                    list_status.append('Fail')
                else:
                    list_status.append('Pass')
        self.driver.close()

        if "Fail" not in list_status:
            assert True
        else:
            assert False


