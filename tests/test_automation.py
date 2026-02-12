import json
import pytest
from faker import Faker
from selenium.webdriver.common.by import By

from pages.login_page import LoginPage
from pages.form_page import FormPage

fake = Faker()


# @pytest.mark.parametrize("username, password", [
#     ("standard_user", "secret_sauce"),
#     ("problem_user", "secret_sauce"),
#     ("performance_glitch_user", "secret_sauce")
# ])
@pytest.fixture
def config_data():
    with open("config.json") as config_file:
        return json.load(config_file)


def test_sauce_demo_workflow(driver, config_data):
    login_page = LoginPage(driver)
    form_page = FormPage(driver)

    # Task 2: Login Automation
    driver.get(config_data["url"])
    login_page.login(config_data["username"], config_data["password"])

    # Task 3: Assertion for Dashboard
    assert "inventory.html" in driver.current_url, "Login failed or dashboard not reached"


    # Task 2 & 4: Form Submission with Faker
    form_page.complete_checkout(
        fname=fake.first_name(),
        lname=fake.last_name(),
        pcode=fake.zipcode()
    )

    # Final Assertion
    success_text = form_page.get_success_message()
    assert success_text == "Thank you for your order!", f"Expected success message, but got {success_text}"
