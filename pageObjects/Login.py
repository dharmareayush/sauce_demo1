from selenium.webdriver.common.by import By

class Login():
    txt_box_uname_id="user-name"
    txt_box_pwd_id="password"
    btn_login_id="login-button"
    conf_txt_xpath="//div[@class='app_logo']"

    def __init__(self,driver):
        self.driver=driver

    def setUname(self,uname):
        self.driver.find_element(By.ID,self.txt_box_uname_id).send_keys(uname)

    def setPwd(self,pwd):
        self.driver.find_element(By.ID,self.txt_box_pwd_id).send_keys(pwd)

    def clickLogin(self):
        self.driver.find_element(By.ID,self.btn_login_id).click()

    def getconfirmationmssg(self):
        try:
            return self.driver.find_element(By.XPATH,self.conf_txt_xpath).is_displayed()
        except:
            return False