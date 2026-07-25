import pytest

from pageObjects.Login import Login
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen

class Test_001_AccountReg:
    baseURL=ReadConfig.getApplicationURL()
    logger=LogGen.loggen()

    @pytest.mark.sanity
    def test_account_login(self,setup):
        self.logger.info("**** test001_Login  started****")
        self.driver=setup
        self.driver.get(self.baseURL)
        self.logger.info("Launching Application")
        self.driver.maximize_window()

        self.loginpage=Login(self.driver)
        self.logger.info("Entering username and password")
        self.loginpage.setUname("standard_user")
        self.loginpage.setPwd("secret_sauce")
        self.logger.info("Clicking on Login")
        self.loginpage.clickLogin()
        self.confmssg=self.loginpage.getconfirmationmssg()
        self.driver.close()
        if self.confmssg=="Swag Labs":
            assert True
        else:
            assert False