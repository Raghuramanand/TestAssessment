import requests
from selenium.webdriver.common.by import By

class OpinionPage:
    ARTICLES = (By.XPATH, "//article")

    def __init__(self, driver, base_page, translator):
        self.driver = driver
        self.base = base_page
        self.translator = translator

    def get_articles(self, limit=5):
        articles = self.base.find_elements(self.ARTICLES)
        return articles[:limit]

    def extract_article_info(self, article, index):
        title = article.find_element(By.XPATH, './header/h2/a').text.strip()
        content = article.find_element(By.XPATH, './p').text.strip()

        try:
            image = article.find_element(By.XPATH, './/img')
            img_url = image.get_attribute('src')
            response = requests.get(img_url)
            if response.status_code == 200:
                with open(f"article_{index}.jpg", "wb") as f:
                    f.write(response.content)
                print("Image downloaded successfully.")
        except:
            pass

        translated_title = self.translator('es', 'en', title)
        print(f"******Article {index+1}******\nTitle: {title}\nContent:\n{content}")
        print(f"English translation of the Title:{translated_title}")
        return translated_title