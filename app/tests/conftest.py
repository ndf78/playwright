import pytest

from src.core.setupBeforeTestCase import SetupBeforeTestCase
from src.core.setupBeforeTestSuite import SetupBeforeTestSuite
from src.core.navigateur import Navigateur

from src.project.pages.HomePage import HomePage
from src.project.pages.CarrieresPage import CarrieresPage
from src.project.pages.ToutesNosOffresPage import ToutesNosOffresPage

from src.core.allureScreenshotFailure import allureScreenshotFailure


setupBeforeTestSuite = SetupBeforeTestSuite
testSuiteVariables = setupBeforeTestSuite.creationDictionnaireTestSuiteVariables()

############################################
###### hooks de configuration de test ######
############################################

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    yield
    allureScreenshotFailure(item)

###############################################
###### fixtures de configuration de test ######
###############################################

@pytest.fixture(scope="function", autouse=True)
def setupBeforeTestCase(output_path, request):
    setupBeforeTestCase = SetupBeforeTestCase()
    dictionnaireTestCaseVariables = setupBeforeTestCase.creationDictionnaireTestCaseVariables()
    dictionnaireTestCaseVariables = setupBeforeTestCase.ajoutVariableDansDictionnaireTestCaseVariables("output_path", output_path)
    setupBeforeTestCase.generationTestDirectory(dictionnaireTestCaseVariables["output_path"])
    return dictionnaireTestCaseVariables

@pytest.fixture(scope="function")
def browser_context_args(browser_context_args, setupBeforeTestCase):
    dictionnaireTestCaseVariables = setupBeforeTestCase
    return {
        **browser_context_args,
        "viewport": {"width": 1366, "height": 768},
        "locale": "fr-FR",
        "record_har_path": f"{dictionnaireTestCaseVariables["output_path"]}/network_traffic.har"
        }

@pytest.fixture(scope="function")
def navigateur(page, setupBeforeTestCase):
    dictionnaireTestCaseVariables = setupBeforeTestCase
    navigateur = Navigateur(page, dictionnaireTestCaseVariables)
    yield navigateur

#########################################
###### fixtures des pages a tester ######
#########################################

@pytest.fixture(scope="function")
def homePage(page, setupBeforeTestCase):
    dictionnaireTestCaseVariables = setupBeforeTestCase
    homePage = HomePage(page, dictionnaireTestCaseVariables)
    yield homePage

@pytest.fixture(scope="function")
def carrieresPage(page, setupBeforeTestCase):
    dictionnaireTestCaseVariables = setupBeforeTestCase    
    carrieresPage = CarrieresPage(page, dictionnaireTestCaseVariables)
    yield carrieresPage

@pytest.fixture(scope="function")
def toutesNosOffresPage(page, setupBeforeTestCase):
    dictionnaireTestCaseVariables = setupBeforeTestCase    
    toutesNosOffresPage = ToutesNosOffresPage(page, dictionnaireTestCaseVariables)
    yield toutesNosOffresPage
