"""Простые общие функции для парсеров."""
import re
from datetime import datetime

MONTHS = {
    "января": "01", "февраля": "02", "марта": "03", "апреля": "04",
    "мая": "05", "июня": "06", "июля": "07", "августа": "08",
    "сентября": "09", "октября": "10", "ноября": "11", "декабря": "12",
}

CATEGORIES = [
    "Наука и инновации", "Образование", "Студенческая жизнь", "Спорт",
    "Культура и творчество", "Международная деятельность",
    "Сотрудничество и партнёрство", "Объявления и события",
    "Абитуриентам", "Без категории",
]


def normalize_date(value):
    """Возвращает дату в едином виде YYYY-MM-DD."""
    if not value:
        return datetime.now().strftime("%Y-%m-%d")
    text = " ".join(value.strip().lower().split())
    if text in ("сегодня", "today"):
        return datetime.now().strftime("%Y-%m-%d")
    if text in ("вчера", "yesterday"):
        from datetime import timedelta
        return (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")

    # Например, 5 февраля 2026
    match = re.search(r"(\d{1,2})\s+([а-яё]+)\s+(\d{4})", text)
    if match:
        day, month, year = match.groups()
        month_num = MONTHS.get(month)
        if month_num:
            try:
                return datetime(int(year), int(month_num), int(day)).strftime("%Y-%m-%d")
            except ValueError:
                pass

    # Числовые даты: 05.02.2026, 05/02/2026, 2026-02-05
    for fmt in ("%d.%m.%Y", "%d/%m/%Y", "%Y-%m-%d", "%d-%m-%Y", "%d.%m.%y"):
        try:
            return datetime.strptime(text[:10], fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass

    # Если дата на сайте странная, не ломаем парсер.
    return datetime.now().strftime("%Y-%m-%d")


def guess_category(text):
    """Простая запасная классификация, если сайт не указал категорию явно."""
    text = (text or "").lower()
    rules = [
        (["абитуриент", "поступлен", "приемная кампания", "день открытых дверей"], "Абитуриентам"),
        (["спорт", "соревнован", "чемпионат", "турнир", "матч"], "Спорт"),
        (["наук", "исследован", "ученые", "учёные", "лаборатор", "инновац"], "Наука и инновации"),
        (["студент", "общежити", "студенческ", "волонтер", "волонтёр"], "Студенческая жизнь"),
        (["международ", "зарубеж", "иностранн", "международн"], "Международная деятельность"),
        (["партнер", "партнёр", "сотрудничеств", "соглашение", "компани"], "Сотрудничество и партнёрство"),
        (["культур", "выставк", "концерт", "творчеств", "фестиваль"], "Культура и творчество"),
        (["образован", "обучен", "курс", "лекци", "образовательн"], "Образование"),
        (["форум", "конференц", "мероприят", "объявлен", "регистрац"], "Объявления и события"),
    ]
    for words, category in rules:
        if any(word in text for word in words):
            return category
    return "Без категории"


def make_news(title, link, date="", content="", category="", university=""):
    text = f"{title or ''} {content or ''}"
    return {
        "title": (title or "Без заголовка").strip(),
        "link": link.strip(),
        "published_date": normalize_date(date),
        "content": (content or "").strip(),
        "category": category if category in CATEGORIES else guess_category(text),
        "university": university,
    }
