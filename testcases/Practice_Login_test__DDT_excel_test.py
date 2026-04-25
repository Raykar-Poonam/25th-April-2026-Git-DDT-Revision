from pageobjects.Practice_LoginPage import Practice_Login
import pytest
import allure
from allure_commons.types import AttachmentType
from utilities.readLogger import Loggen
from utilities import ExcelMethods
from selenium.webdriver.common.by import By

pytest.mark.usefixtures("setup")


class Test_Login:
    log = Loggen.generate_log()
    Excel_Path = "C:\\Users\\aksha\\PycharmProjects\\PythonProject2\\testcases\\Test Data\\Testcase_data01.xlsx"

    @pytest.mark.DDTexcel
    def test_login_TC01(self, setup):
        self.log.info("Test Case test_login_TC01 Started")
        self.log.info("Opening Web browser and Navigating to Pratice Login Page")
        self.driver = setup
        lp = Practice_Login(self.driver)
        self.log.info("Finding Max Row number")
        rownos = ExcelMethods.row_num(self.Excel_Path, "Sheet1")
        self.log.info("Declaring Empty TestCase_Status_List ")

        TestCase_Status_List = []
        self.log.info("Starting FOR LOOP for collecting Data(Row wise) from Excel File for different Test cases")
        for r in range(2, rownos + 1):

            self.driver.delete_all_cookies()
            self.driver.get("https://practice.expandtesting.com/login")
            lp = Practice_Login(self.driver)
            self.log.info("Reading Username from Excel File for r = " + str(r))
            username = ExcelMethods.readData(self.Excel_Path, "Sheet1", r, 2)
            self.log.info("Reading Password from Excel File for r = " + str(r))
            password = ExcelMethods.readData(self.Excel_Path, "Sheet1", r, 3)

            self.log.info("Entering Username for r = " + str(r))
            lp.Enter_Username(username)
            self.log.info("Entering Password for r = " + str(r))
            lp.Enter_Password(password)
            self.log.info("Clicking Login Button for r = " + str(r))
            lp.CLick_LoginButton()
            self.log.info("Validating Login Status for r = " + str(r))

            Actual_Result = lp.Validate_LoginStatus()
            self.log.info("Actual Result for r = " + str(r) + " --> " + str(Actual_Result))
            Expected_Result = ExcelMethods.readData(self.Excel_Path, "Sheet1", r, 4)
            self.log.info("Expected Result for r = " + str(r) + " --> " + str(Expected_Result))

            if Expected_Result == "Pass" and Actual_Result == "Pass":
                self.log.info("Both Actual Result and Expected Result are Pass")
                self.log.info("Updating TestCase_Status_List as PASS")
                TestCase_Status_List.append("PASS")
                self.log.info("Entering Actual Result in the Excel File as Pass for r = " + str(r))
                ExcelMethods.writeData(self.Excel_Path, "Sheet1", r, 5, "Pass")
                self.log.info("Taking Pass Screenshot for r = " + str(r))
                self.driver.save_screenshot(
                    f"C:\\Users\\aksha\\PycharmProjects\\PythonProject2\\Screenshots\\test_login_TC01_PASS_for_{r}_row.png")
                self.log.info("Taking Allure Pass Screenshot for r = " + str(r))
                allure.attach(self.driver.get_screenshot_as_png(), name="test_login_TC01_Pass.png",
                              attachment_type=AttachmentType.PNG)
                self.log.info("Logging Out for r = " + str(r))
                # self.driver.find_element(By.XPATH, "//i[normalize-space()= 'Logout']").click()
                lp.Click_Logout()

            elif Expected_Result == "Fail" and Actual_Result == "Fail":
                self.log.info("Both Actual Result and Expected Result are Fail")
                self.log.info("Updating TestCase_Status_List as PASS")
                TestCase_Status_List.append("PASS")
                self.log.info("Entering Actual Result in the Excel File as Fail for r = " + str(r))
                ExcelMethods.writeData(self.Excel_Path, "Sheet1", r, 5, "Fail")
                self.log.info("Taking Pass Screenshot for r = " + str(r))
                self.driver.save_screenshot(
                    f"C:\\Users\\aksha\\PycharmProjects\\PythonProject2\\Screenshots\\test_login_TC01_PASS_for_{r}_row.png")
                self.log.info("Taking Allure Pass Screenshot for r = " + str(r))
                allure.attach(self.driver.get_screenshot_as_png(), name="test_login_TC01_Pass.png",
                              attachment_type=AttachmentType.PNG)

            else:
                self.log.info("Updating TestCase_Status_List as FAIL")
                TestCase_Status_List.append("FAIL")
                self.log.info("Taking Fail Screenshot for r = " + str(r))
                self.driver.save_screenshot(
                    f"C:\\Users\\aksha\\PycharmProjects\\PythonProject2\\Screenshots\\test_login_TC01_FAIL_for_{r}_row.png")
                self.log.info("Taking Allure Fail Screenshot for r = " + str(r))
                allure.attach(self.driver.get_screenshot_as_png(), name="test_login_TC01_Fail.png",
                              attachment_type=AttachmentType.PNG)
                self.log.info("Logging Out for r = " + str(r))
                self.driver.find_element(By.XPATH, "//i[normalize-space()= 'Logout']").click()

        self.log.info("TestCase_Status_List" + str(TestCase_Status_List))
        assert "FAIL" not in TestCase_Status_List, "one or more test cases Failed! "
        self.log.info("End of FOR LOOP")
        self.log.info("Test Case test_login_TC01 Execution Completed")
