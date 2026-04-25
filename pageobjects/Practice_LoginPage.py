from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Practice_Login:
    Input_Username_ID = "username"
    Input_Password_ID = "password"
    Button_Login_XPATH = "//button[@id='submit-login']"
    Validate_LoginStatus_XPATH = "//b[normalize-space()='You logged into a secure area!']"

    def __init__(self, driver):
        self.driver = driver

    def Enter_Username(self, username):
        self.driver.find_element(By.ID, self.Input_Username_ID).send_keys(username)

    def Enter_Password(self, password):
        self.driver.find_element(By.ID, self.Input_Password_ID).send_keys(password)

    # def CLick_LoginButton(self):
    #     # self.driver.find_element(By.ID, self.Button_Login_ID).click()
    #     # def CLick_LoginButton(self):
    #     wait = WebDriverWait(self.driver, 10)
    #
    #     element = wait.until(EC.presence_of_element_located((By.XPATH, self.Button_Login_XPATH)))
    #
    #     self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
    #
    #     wait.until(EC.element_to_be_clickable((By.XPATH, self.Button_Login_XPATH))).click()

    def CLick_LoginButton(self):

        wait = WebDriverWait(self.driver, 10)
        element = wait.until(EC.presence_of_element_located((By.XPATH, self.Button_Login_XPATH))        )
        self.driver.execute_script("arguments[0].click();", element)

    def Click_Logout(self):
        wait = WebDriverWait(self.driver, 10)

        element = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//i[normalize-space()='Logout']"))
        )

        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        element.click()

    def Validate_LoginStatus(self):
        try:
            self.driver.find_element(By.XPATH, self.Validate_LoginStatus_XPATH)
            return "Pass"
        except:
            return "Fail"
