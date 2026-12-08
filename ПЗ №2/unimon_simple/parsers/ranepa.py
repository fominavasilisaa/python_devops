"""Парсер новостей РАНХиГС. Один вызов parse() = один проход по сайту."""
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from .common import make_news

BASE_URL = "https://www.ranepa.ru"
START_URL = "https://www.ranepa.ru/news/"  # Без фильтра по одной теме
HEADERS = {"User-Agent": "Mozilla/5.0"}


def parse():
    result = []
    for page in range(1, 6):
        url = START_URL if page == 1 else f"{START_URL}?PAGEN_1={page}"
        try:
            response = requests.get(url, headers=HEADERS, timeout=20)
            response.raise_for_status()
        except requests.RequestException as error:
            print(f"РАНХиГС: не удалось открыть страницу {page}: {error}")
            continue

        soup = BeautifulSoup(response.text, "html.parser")
        cards = soup.select(".nl-news__item .nl-card")
        for card in cards:
            link_tag = card if card.name == "a" else card.select_one("a[href]")
            if not link_tag:
                continue
            link = urljoin(BASE_URL, link_tag.get("href", ""))
            title_tag = card.select_one(".nl-card__heading")
            date_tag = card.select_one(".nl-card__date")
            title = title_tag.get_text(" ", strip=True) if title_tag else card.get_text(" ", strip=True)
            date = date_tag.get_text(" ", strip=True) if date_tag else ""
            if link and title:
                result.append(make_news(title, link, date, university="РАНХиГС"))
    return result
