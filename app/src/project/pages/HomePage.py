import yaml, allure, os
from playwright.sync_api import expect
from ...core.customFunctions import screenshot

class HomePage:
    def __init__(self, page, dictionnaireTestCaseVariables, config_path="/workspace/src/project/locators/HomeLocators.yaml"):
        with open(config_path, 'r') as file:
            self.config = yaml.safe_load(file)
        self.page = page
        self.dictionnaireTestCaseVariables = dictionnaireTestCaseVariables

    @allure.step("Valider les cookies")
    def validerCookies(self):
        screenshotPath = os.path.join(self.dictionnaireTestCaseVariables["output_path"], "cookies.png")
        screenshotName = "cookies"
        screenshot(self.page, screenshotPath, screenshotName)
        locator = self.config["HomePage"]["validerCookies"]["locators"]
        self.page.locator(locator).click()

    @allure.step("Accéder à la page Carrières")
    def accederPageCarrieres(self):
        locator = self.config["HomePage"]["accederPageCarrieres"]["locators"]
        self.page.locator(locator).click()


    