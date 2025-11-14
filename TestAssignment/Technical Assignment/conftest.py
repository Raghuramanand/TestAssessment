import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

# Define BrowserStack capabilities for desktop + mobile
BROWSERSTACK_CAPS = [
    {
        "browserName": "Chrome",
        "browserVersion": "latest",
        "bstack:options": {
            "os": "Windows",
            "osVersion": "10",
            "projectName": "BrowserStackAssignment",
            "buildName": "Build1",
            "sessionName": "Desktop Chrome"
        }
    },
    {
        "browserName": "Firefox",
        "browserVersion": "latest",
        "bstack:options": {
            "os": "OS X",
            "osVersion": "Monterey",
            "projectName": "BrowserStackAssignment",
            "buildName": "Build1",
            "sessionName": "Desktop Firefox"
        }
    },
    {
        "browserName": "Edge",
        "browserVersion": "latest",
        "bstack:options": {
            "os": "Windows",
            "osVersion": "11",
            "projectName": "BrowserStackAssignment",
            "buildName": "Build1",
            "sessionName": "Desktop Edge"
        }
    },
    {
        "browserName": "Safari",
        "browserVersion": "latest",
        "bstack:options": {
            "os": "OS X",
            "osVersion": "Ventura",
            "projectName": "BrowserStackAssignment",
            "buildName": "Build1",
            "sessionName": "Desktop Safari"
        }
    },
    {
        "bstack:options": {
            "deviceName": "Samsung Galaxy S23",
            "osVersion": "13.0",
            "realMobile": "true",
            "projectName": "BrowserStackAssignment",
            "buildName": "Build1",
            "sessionName": "Mobile Android Chrome"
        }
    }
]

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome",
                     help="Browser option: chrome, firefox, edge, browserstack")
    parser.addoption("--headless", action="store_true", default=False,
                     help="Run browser in headless mode")
    parser.addoption("--bstack-username", action="store", default=None,
                     help="BrowserStack username (or set BROWSERSTACK_USERNAME env var)")
    parser.addoption("--bstack-accesskey", action="store", default=None,
                     help="BrowserStack access key (or set BROWSERSTACK_ACCESS_KEY env var)")

def pytest_runtest_makereport(item, call):
    outcome = pytest.TestReport.from_item_and_call(item, call)
    if "driver" in item.fixturenames and call.when == "call":
        item._driver_outcome = outcome

@pytest.fixture(params=BROWSERSTACK_CAPS, scope="function")
def driver(request):
    browser = request.config.getoption("--browser").lower()
    headless = request.config.getoption("--headless")

    if browser == "browserstack":
        caps = request.param

        # Get credentials from CLI or environment
        username = request.config.getoption("--bstack-username") or os.getenv("BROWSERSTACK_USERNAME")
        accesskey = request.config.getoption("--bstack-accesskey") or os.getenv("BROWSERSTACK_ACCESS_KEY")

        if not username or not accesskey:
            raise ValueError("BrowserStack credentials must be provided via CLI options or environment variables")

        # Inject credentials dynamically
        if "bstack:options" in caps:
            caps["bstack:options"]["userName"] = username
            caps["bstack:options"]["accessKey"] = accesskey

        options = ChromeOptions()
        for key, value in caps.items():
            options.set_capability(key, value)

        driver = webdriver.Remote(
            command_executor="https://hub.browserstack.com/wd/hub",
            options=options
        )

    elif browser == "chrome":
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_experimental_option("excludeSwitches", ["enable-logging"])
        driver = webdriver.Chrome(options=options)

    elif browser == "firefox":
        options = FirefoxOptions()
        if headless:
            options.add_argument("--headless")
        driver = webdriver.Firefox(options=options)

    elif browser == "edge":
        options = EdgeOptions()
        if headless:
            options.add_argument("--headless=new")
        driver = webdriver.Edge(options=options)

    else:
        raise ValueError(f"Unsupported browser: {browser}")

    yield driver

    # Report status to BrowserStack
    outcome = getattr(request.node, "_driver_outcome", None)
    if outcome and browser == "browserstack":
        if outcome.passed:
            driver.execute_script(
                'browserstack_executor: {"action": "setSessionStatus", "arguments": {"status":"passed","reason":"All assertions passed"}}'
            )
        elif outcome.failed:
            driver.execute_script(
                f'browserstack_executor: {{"action": "setSessionStatus", "arguments": {{"status":"failed","reason":"{outcome.longrepr}"}}}}'
            )
        elif outcome.skipped:
            driver.execute_script(
                'browserstack_executor: {"action": "setSessionStatus", "arguments": {"status":"skipped","reason":"Test skipped"}}'
            )

    driver.quit()
