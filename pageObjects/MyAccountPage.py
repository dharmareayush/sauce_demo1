from selenium.webdriver.common.by import By
import time

class MyAccountPage():
    link_logout_id="logout_sidebar_link"
    sidebar_menu_id="react-burger-menu-btn"

    def __init__(self, driver):
        self.driver=driver

    def clickMenu(self):
        self.driver.find_element(By.ID, self.sidebar_menu_id).click()
        time.sleep(3)

    def clickLogout(self):
        self.driver.find_element(By.ID, self.link_logout_id).click()