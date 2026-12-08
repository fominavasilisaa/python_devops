"""Парсер новостей РЭУ."""
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from .common import make_news

BASE_URL = "https://www.rea.ru"
HEADERS = {"User-Agent": "Mozilla/5.0"}


def parse():
    result = []
    for page in range(1, 11):
        url = f"{BASE_URL}/news?tree-content-path=news&page={page}&per-page=12"
        try:
            response = requests.get(url, headers=HEADERS, timeout=15)
            response.raise_for_status()
        except requests.RequestException as error:
            print(f"РЭУ: ошибка страницы {page}: {error}")
            continue

        soup = BeautifulSoup(response.text, "html.parser")
        cards = soup.select("a.catalog__item-content")
        if not cards:
            break
        for card in cards:
            title_tag = card.select_one(".catalog__item-title")
            date_tag = card.select_one(".catalog__item-date")
            title = title_tag.get_text(" ", strip=True) if title_tag else card.get_text(" ", strip=True)
            date = date_tag.get_text(" ", strip=True) if date_tag else ""
            link = urljoin(BASE_URL, card.get("href", "")).split("?")[0]
            if not title or not link:
                continue

            content = ""
            category = ""
            try:
                detail_response = requests.get(link, headers=HEADERS, timeout=15)
                detail_response.raise_for_status()
                detail = BeautifulSoup(detail_response.text, "html.parser")
                content_tag = detail.select_one(".catalog-detail__text")
                tag = detail.select_one("li.catalog-detail__tag")
                if content_tag:
                    content = content_tag.get_text(" ", strip=True)
                if tag:
                    site_category = tag.get_text(" ", strip=True).lower()
                    category_map = {
                        "наука": "Наука и инновации", "спорт": "Спорт",
                        "абитуриентам": "Абитуриентам", "в мире": "Международная деятельность",
                        "образование": "Образование", "студенчество": "Студенческая жизнь",
                        "международная деятельность": "Международная деятельность",
                        "проекты": "Сотрудничество и партнёрство", "университет": "Культура и творчество",
                    }
                    category = category_map.get(site_category, "")
            except requests.RequestException as error:
                print(f"РЭУ: не удалось открыть новость {link}: {error}")

            result.append(make_news(title, link, date, content, category, "РЭУ"))
    return result
