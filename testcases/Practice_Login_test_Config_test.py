from pageobjects.Practice_LoginPage import Practice_Login
import pytest
from utilities.readconfigfile import Readconfig

pytest.mark.usefixtures("setup")
class Test_Login:

    @pytest.mark.config
    def test_login_TC01(self,setup):


        self.driver = setup
        lp = Practice_Login(self.driver)

        username = Readconfig.getUsername()
        password = Readconfig.getpassword()

        lp.Enter_Username(username)
        lp.Enter_Password(password)
        lp.CLick_LoginButton()
        if lp.Validate_LoginStatus() == "Pass":
            assert True
        else:
            assert False