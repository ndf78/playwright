import os

class SetupBeforeTestCase:
    def creationDictionnaireTestCaseVariables(self):
        testCaseVariables = {}
        self.testCaseVariables = testCaseVariables
        return self.testCaseVariables

    def ajoutVariableDansDictionnaireTestCaseVariables(self, key, value):
        self.testCaseVariables[key] = value
        return self.testCaseVariables

    def generationTestDirectory(self, output_path):
        os.makedirs(output_path, exist_ok=True)
