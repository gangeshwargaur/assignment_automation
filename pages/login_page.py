from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME_FIELD = (By.ID, "user-name")
    PASSWORD_FIELD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    INVENTORY_CONTAINER = (By.ID, "inventory_container")

    def __init__(self, driver):
        super().__init__(driver)
        self.HEADER_TITLE = None

    def login(self, user, pwd):
        self.type(self.USERNAME_FIELD, user)
        self.type(self.PASSWORD_FIELD, pwd)
        self.click(self.LOGIN_BUTTON)

    def is_dashboard_visible(self):
        return self.find(self.INVENTORY_CONTAINER).is_displayed()

    def get_title(self):
        # Finds the element and returns its text content
        return self.find(self.HEADER_TITLE).text
