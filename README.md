 UI Automation 
 ==============================
A automated testing framework for SauceDemo, built using Python, Selenium, and Pytest. 
This project demonstrates the Page Object Model (POM) design pattern, data-driven testing,
and automated logging.

 # Project Architecture
===============================
The project is structured to separate test logic from page-specific actions, making it easy to 
maintain and scale.

pages/: Contains Page Objects that encapsulate browser interactions.

tests/: Contains the test cases and workflow logic.

config.json: Global configuration for URLs and credentials.

conftest.py: Shared fixtures for WebDriver initialization.

🚀 Key Features
Dynamic Data: Integrates the Faker library to generate unique checkout information 
(names, zip codes) for every test run.

Robust Syncing: Implements WebDriverWait for handling asynchronous element loading.



 # Setup and Installation

Prerequisites
Python 3.8 or higher

Chrome / Edge / Firefox browser installed

Corresponding WebDriver (managed via webdriver-manager recommended)

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
🧪 Running Tests
Run all tests in the suite:


Bash
pytest tests/test_automation.py

 # Configuration 
   config.json
Ensure your configuration file is set up in the root directory:

JSON
{
  "url": "https://www.saucedemo.com",
  "password": "secret_sauce"
}
📜 Dependencies
selenium - Browser automation

pytest - Testing framework

faker - Synthetic data generation

pytest-selenium - Selenium integration for Pytest