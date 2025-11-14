import re
from collections import Counter
from pages.base_page import BasePage
from pages.home_page import HomePage
from pages.opinion_page import OpinionPage
from utils.translator import google_translate_api

def test_el_pais_opinion(driver):
    base = BasePage(driver)
    home = HomePage(driver, base)
    opinion = OpinionPage(driver, base, google_translate_api)

    home.open()
    home.accept_cookies()
    home.validate_title()
    home.go_to_opinion()
    articles = opinion.get_articles()
    headers = []
    for i, article in enumerate(articles):
        translated_title = opinion.extract_article_info(article, i)
        headers.append(translated_title)

    words = []
    for header in headers:
        cleaned = re.findall(r'\b\w+\b', header.lower())
        words.extend(cleaned)

    word_counts = Counter(words)
    print("All 5 translated headers")
    print(headers)
    print("**Words repeated more than twice in the headers combined**")
    found = False
    for word, count in word_counts.items():
        if count > 2:
            print(f"{word}: {count}")
            found = True

    if not found:
        print("No words were repeated more than twice across the headers.")