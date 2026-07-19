import allure, re
from pathlib import Path

# Fonction récupéré sur la documentation de allure
# https://allurereport.org/docs/guides/playwright-pytest-screenshots/#_3-automatic-screenshots-on-failure
def allureScreenshotFailure(item):
    # A regular expression to match the file names of the screenshots taken on test failures
    SCREENSHOT_NAME_PATTERN = re.compile(r"^test-failed-\d+\.png$")

    try:
        artifacts_dir = item.funcargs.get("output_path")
        if artifacts_dir:
            artifacts_dir_path = Path(artifacts_dir)
            if artifacts_dir_path.is_dir():
                for file in artifacts_dir_path.iterdir():
                    if file.is_file() and SCREENSHOT_NAME_PATTERN.match(file.name):
                        allure.attach.file(
                            str(file),
                            name=file.name,
                            attachment_type=allure.attachment_type.PNG,
                        )
    except Exception as e:
        print(f"Error taking screenthot: {e}")
