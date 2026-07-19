import yaml, allure
from playwright.sync_api import expect

class CarrieresPage:
    def __init__(self, page, dictionnaireTestCaseVariables, config_path="/workspace/src/project/locators/CarrieresLocators.yaml"):
        with open(config_path, 'r') as file:
            self.config = yaml.safe_load(file)
        self.page = page
        self.dictionnaireTestCaseVariables = dictionnaireTestCaseVariables

    @allure.step("Accéder à la page Toutes Nos Offres")
    def accederPageToutesNosOffres(self):
        locator = self.config["CarrieresPage"]["accederPageToutesNosOffres"]["locators"]
        self.page.locator(locator).click()


    