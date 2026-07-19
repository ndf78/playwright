import allure
from playwright.sync_api import Page

def ajouterScreenshotAuRapport(path, name):
    with open(path, 'rb') as f:
        openScreenshot = f.read()
    allure.attach(
    openScreenshot,
    name=name,
    attachment_type=allure.attachment_type.PNG
    )

def screenshot(page: Page, path, name): 
    page.screenshot(path=path)
    ajouterScreenshotAuRapport(path, name)

