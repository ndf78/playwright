import yaml, allure
from ...core.customFunctions import *
from playwright.sync_api import expect


class ToutesNosOffresPage:
    def __init__(self, page, dictionnaireTestCaseVariables, config_path="/workspace/src/project/locators/ToutesNosOffresLocators.yaml"):
        with open(config_path, 'r') as file:
            self.config = yaml.safe_load(file)
        self.page = page
        self.dictionnaireTestCaseVariables = dictionnaireTestCaseVariables

    @allure.step("Renseigner la barre de recherche")
    def renseignerBarreDeRecherche(self):
        locator = self.config["ToutesNosOffresPage"]["renseignerBarreDeRecherche"]["locators"]
        text = self.config["ToutesNosOffresPage"]["renseignerBarreDeRecherche"]["text"]
        self.page.fill(locator, text)

    @allure.step("Lancer la recherche")
    def lancerRecherche(self):
        locator = self.config["ToutesNosOffresPage"]["lancerRecherche"]["locators"]
        self.page.locator(locator).click()

    @allure.step("Vérifier le résultat de la recherche")
    def verifierResultatRecherche(self):
        locator = self.config["ToutesNosOffresPage"]["verifierResultatRecherche"]["locators"]
        expect(self.page.locator(locator)).to_be_visible()
