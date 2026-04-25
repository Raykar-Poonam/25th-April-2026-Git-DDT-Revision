from pageobjects.Practice_LoginPage import Practice_Login
import pytest
from utilities.readconfigfile import Readconfig
from utilities.readLogger import Loggen

pytest.mark.usefixtures("setup")


class Test_Login:
    log = Loggen.generate_log()

    @pytest.mark.DDTparams
    def test_login_TC01(self, setup, DataforLogin):
        self.log.info("Test Case test_login_TC01 Started")
        self.log.info("Opening Web browser and Navigating to Pratice Login Page")
        self.driver = setup
        lp = Practice_Login(self.driver)

        username = DataforLogin[0]
        password = DataforLogin[1]

        self.log.info("Entering Username ")
        lp.Enter_Username(username)
        self.log.info("Entering Password ")
        lp.Enter_Password(password)
        self.log.info("Clicking Login Button ")
        lp.CLick_LoginButton()
        self.log.info("Validating Login Status ")

        Actual_Result = lp.Validate_LoginStatus()
        Expected_Result = DataforLogin[2]

        TestCase_Status_List = []
        if Expected_Result == "Pass" and Actual_Result == "Pass":
            self.log.info("Updating TestCase_Status_List as PASS")
            TestCase_Status_List.append("PASS")
            # self.log.info("Test Case test_login_TC01 Passed ")
            self.log.info("Taking Test Case test_login_TC01 Pass Screenshot ")
            self.driver.save_screenshot(
                "C:\\Users\\aksha\\PycharmProjects\\PythonProject2\\Screenshots\\test_login_TC01_PASS.png")


        elif Expected_Result == "Fail" and Actual_Result == "Fail":
            self.log.info("Updating TestCase_Status_List as PASS")
            TestCase_Status_List.append("PASS")
            # self.log.info("Test Case test_login_TC01 Passed ")
            self.log.info("Taking Test Case test_login_TC01 Pass Screenshot ")
            self.driver.save_screenshot(
                "C:\\Users\\aksha\\PycharmProjects\\PythonProject2\\Screenshots\\test_login_TC01_PASS.png")


        else:
            self.log.info("Updating TestCase_Status_List as FAIL")
            TestCase_Status_List.append("FAIL")
            self.log.info("Taking Test Case test_login_TC01 Fail Screenshot ")
            self.driver.save_screenshot(
                "C:\\Users\\aksha\\PycharmProjects\\PythonProject2\\Screenshots\\test_login_TC01_FAIL.png")

        self.log.info("TestCase_Status_List" + str(TestCase_Status_List))
        assert "Fail" not in TestCase_Status_List


    # log.info("Test Case test_login_TC01 Passed ")
    log.info("Test Case test_login_TC01 is Completed")

