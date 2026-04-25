from pageobjects.Practice_LoginPage import Practice_Login
import pytest
from utilities.readconfigfile import Readconfig
from utilities.readLogger import Loggen

pytest.mark.usefixtures("setup")


class Test_Login:
    log = Loggen.generate_log()

    @pytest.mark.log
    def test_login_TC01(self, setup):
        self.log.info("Test Case test_login_TC01 Started")
        self.log.info("Opening Web browser and Navigating to Pratice Login Page")
        self.driver = setup
        lp = Practice_Login(self.driver)

        username = Readconfig.getUsername()
        password = Readconfig.getpassword()

        self.log.info("Entering Username ")
        lp.Enter_Username(username)
        self.log.info("Entering Password ")
        lp.Enter_Password(password)
        self.log.info("Clicking Login Button ")
        lp.CLick_LoginButton()
        self.log.info("Validating Login Status ")
        if lp.Validate_LoginStatus() == "Pass":
            self.log.info("Login Status Validated")
            self.log.info("Test Case test_login_TC01 Passed ")
            self.log.info("Taking Test Case test_login_TC01 Pass Screenshot ")
            self.driver.save_screenshot("C:\\Users\\aksha\\PycharmProjects\\PythonProject2\\Screenshots\\test_login_TC01_PASS.png")
            assert True
        else:
            self.log.info("Login Status Not Validated")
            self.log.info("Test Case test_login_TC01 Failed ")
            self.log.info("Taking Test Case test_login_TC01 Fail Screenshot ")
            self.driver.save_screenshot("C:\\Users\\aksha\\PycharmProjects\\PythonProject2\\Screenshots\\test_login_TC01_FAIL.png")
            assert False
        self.log.info("Test Case test_login_TC01 is Completed")