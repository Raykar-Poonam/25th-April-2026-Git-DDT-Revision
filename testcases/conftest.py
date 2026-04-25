import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

chrome_options = Options()

prefs = {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False,
    "profile.password_manager_leak_detection": False
}

chrome_options.add_experimental_option("prefs", prefs)

chrome_options.add_argument("--disable-notifications")
chrome_options.add_argument("--disable-save-password-bubble")
chrome_options.add_argument("--disable-infobars")

@pytest.fixture()
def setup():
    driver = webdriver.Chrome(options=chrome_options)
    # driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://practice.expandtesting.com/login")

    yield driver
    driver.quit()


@pytest.fixture(params=[("practice", "SuperSecretPassword!", "Pass"),
                        ("practice1", "SuperSecretPassword!", "Fail"),
                        ("practice", "SuperSecretPassword!1", "Fail"),
                        ("practice1", "SuperSecretPassword!1", "Fail"),
                        ])
def DataforLogin(request):
    return request.param
