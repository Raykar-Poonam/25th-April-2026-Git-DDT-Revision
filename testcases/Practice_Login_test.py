from pageobjects.Practice_LoginPage import Practice_Login
import pytest

pytest.mark.usefixtures("setup")
class Test_Login:

    @pytest.mark.general
    def test_login_TC01(self,setup):

        self.driver = setup
        lp = Practice_Login(self.driver)
        lp.Enter_Username("practice")
        lp.Enter_Password("SuperSecretPassword!")
        lp.CLick_LoginButton()
        if lp.Validate_LoginStatus() == "Pass":
            assert True
        else:
            assert False