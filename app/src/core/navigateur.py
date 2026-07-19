import yaml, allure

class Navigateur:
    def __init__(self, page, dictionnaireTestCaseVariables, config_path="/workspace/conf/config.yaml"):
        with open(config_path, 'r') as file:
            self.config = yaml.safe_load(file)
        self.page = page
        self.dictionnaireTestCaseVariables = dictionnaireTestCaseVariables

    @allure.step("Acceder a l'URL")
    def ouvertureNavigateur(self):
        self.page = self.page.goto(self.config['base_url'])
