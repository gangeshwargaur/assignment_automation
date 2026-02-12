from selenium.webdriver.common.by import By

class FormPage:
    def __init__(self, driver):
        self.driver = driver
        self.add_to_cart_btn = (By.ID, "add-to-cart-sauce-labs-backpack")
        self.cart_link = (By.CLASS_NAME, "shopping_cart_link")
        self.checkout_btn = (By.ID, "checkout")
        self.first_name = (By.ID, "first-name")
        self.last_name = (By.ID, "last-name")
        self.postal_code = (By.ID, "postal-code")
        self.continue_btn = (By.ID, "continue")
        self.finish_btn = (By.ID, "finish")
        self.success_header = (By.CLASS_NAME, "complete-header")

    def complete_checkout(self, fname, lname, pcode):
        self.driver.find_element(*self.add_to_cart_btn).click()
        self.driver.find_element(*self.cart_link).click()
        self.driver.find_element(*self.checkout_btn).click()
        self.driver.find_element(*self.first_name).send_keys(fname)
        self.driver.find_element(*self.last_name).send_keys(lname)
        self.driver.find_element(*self.postal_code).send_keys(pcode)
        self.driver.find_element(*self.continue_btn).click()
        self.driver.find_element(*self.finish_btn).click()

    def get_success_message(self):
        return self.driver.find_element(*self.success_header).text