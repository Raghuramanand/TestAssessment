import time
from selenium.webdriver.common.by import By
from langdetect import detect

class HomePage:
    COOKIE_ACCEPT = (By.XPATH, "//button[contains(@aria-label,'Agree')]")
    # SET_LANG = (By.XPATH, "//div[@data-dtm-region='header_cabecera_edicion']/ul[@class='_ls _df']")
    OPINION_LINK = (By.LINK_TEXT, "Opinión")

    def __init__(self, driver, base_page):
        self.driver = driver
        self.base = base_page

    def open(self):
        self.driver.get("https://elpais.com/")
        time.sleep(4)

    def accept_cookies(self):
        try:
            self.base.click(self.COOKIE_ACCEPT)
            print("Cookie banner dismissed.")
        except:
            print("No cookie banner found or already dismissed.")

    def validate_title(self):
        title = self.driver.title
        assert detect(title) == 'es', "Title not Spanish"
        assert "EL PAÍS" in title, "EL PAÍS not in Title"

    def go_to_opinion(self):
        self.base.click(self.OPINION_LINK)
        time.sleep(3)
        assert 'Opinión' in self.driver.title, "Opinion page did not load"