# TestAssignment

**Pytest Automation Guide**

This project demonstrates running Selenium tests with pytest locally and on BrowserStack Automate, including parallel execution across multiple desktop and mobile browsers.

**Prerequisites:**

Python 3.8+

pip

Google Chrome, Firefox, Edge (for local runs)

BrowserStack account (with userName and accessKey)

**Installation:**

Clone this repository.

Install dependencies: **pip install -r requirements.txt**

**Running Tests Locally:**

**Execute from the \Technical Assignment directory**

**Run tests on local browsers:**

pytest --browser=chrome

pytest --browser=firefox

pytest --browser=edge

Add --headless to run without opening a browser window:

pytest --browser=chrome --headless

**Running Tests on BrowserStack:**

**Run tests across multiple desktop and mobile browsers in parallel:**

pytest -n 5 --browser=browserstack --bstack-username=[browserstack_username]  --bstack-accesskey=[browserstack_accesskey]

Eg: pytest -n 5 --browser=browserstack --bstack-username=tony_uahsj  --bstack-accesskey=asdasdasdcxc



Runs 5 parallel threads (Chrome, Firefox, Edge, Safari, Android(chrome)).

Each thread picks one of the capabilities defined in conftest.py..

All sessions are grouped under the project: BrowserStackAssignment and same build
