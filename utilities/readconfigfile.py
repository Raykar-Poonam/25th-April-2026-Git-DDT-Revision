import configparser

config = configparser.RawConfigParser()
config.read("C:\\Users\\aksha\\PycharmProjects\\PythonProject2\\Configurations\\config.ini")


class Readconfig:

    @staticmethod
    def getUsername():
        Username = config.get("login data", "username")
        return Username

    @staticmethod
    def getpassword():
        Password = config.get("login data", "password")
        return Password
