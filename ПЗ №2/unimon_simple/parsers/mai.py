"""Парсер новостей МАИ."""
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from .common import make_news

BASE_URL = "https://mai.ru"
START_URL = "https://mai.ru/press/news/"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "ru-RU,ru;q=0.9,en-US;q=0.8",
    "Referer": "https://mai.ru/",
}


def parse():
    result = []
    for page in range(1, 6):
        url = START_URL if page == 1 else f"{START_URL}?PAGEN_1={page}"
        try:
            response = requests.get(url, headers=HEADERS, timeout=15)
            response.raise_for_status()
        except requests.RequestException as error:
            print(f"МАИ: ошибка страницы {page}: {error}")
            continue

        soup = BeautifulSoup(response.text, "html.parser")
        cards = soup.select("a.card.h-100.card-transition")
        if not cards:
            break
        for card in cards:
            title_tag = card.find("h5")
            date_tag = card.select_one("span.card-pinned-top-end")
            title = title_tag.get_text(" ", strip=True) if title_tag else ""
            date = date_tag.get_text(" ", strip=True) if date_tag else ""
            link = urljoin(BASE_URL, card.get("href", ""))
            if title and link:
                # Если сайт не показывает отдельную категорию, категория определяется по тексту.
                result.append(make_news(title, link, date, card.get_text(" ", strip=True), university="МАИ"))
    return result
