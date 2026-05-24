# Playwright Pytest Automation Framework with POM 
A scalable web automation framework built using **Python**, **Playwright**, and **Pytest**, implementing the **Page Object Model (POM)** design pattern. It features dynamic test data injection, automatic failure artifact capturing, and comprehensive HTML reporting.

## 🚀 Getting Started
Follow these steps to set up and execute the test suite locally:

1. Clone the reop
2. Install requirements using the command:
```pip install -r requirements.txt```
3. Run the tests using the command: 
```pytest --html=reports.html --self-contained-html```
4. Results can be seen in the reports.html file
5. Add the tag '--headed' in the 'addopts' of pytest.ini file to run the test in headed mode
```addopts = --headed --browser chromium --screenshot=only-on-failure --video=retain-on-failure --timeout=10000```

HTML Report Screenshot:

![HTML Report Screenshot](HTMLReportScreenshot.jpg)

Note:
* This framework follow POM (Page Object Model) and pages are kept under the folder 'pages'
* All the tests are placed inside the folder 'tests'
* Base URL can be configured in the pytest.ini file
* pytest.ini file also has the configuration to take screenshot and video on all failed test cases
* pytest.ini also has explicit timeout configured to 10 seconds using a plugin called 'pytest-timeout'
* Test data like email and password are configurable and placed under data/test_data.json
* There is read_json.py under the utilities folder that helps in reading the test_data.json file
* Web-First Assertion 'expect' is used which explicitly waits for the configured wait-time