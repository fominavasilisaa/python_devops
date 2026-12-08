"""Создание баз и простое сохранение новостей."""
import sqlite3
from datetime import datetime
from pathlib import Path
from parsers.common import CATEGORIES, normalize_date

UNIVERSITIES = ["РАНХиГС", "РЭУ", "МАИ"]


def connect(path):
    return sqlite3.connect(path)


def init_news_db(path):
    with connect(path) as con:
        con.execute("CREATE TABLE IF NOT EXISTS news_categories (category_id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL)")
        con.execute("CREATE TABLE IF NOT EXISTS universities (university_id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL)")
        con.execute("""CREATE TABLE IF NOT EXISTS news (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT,
            link TEXT UNIQUE NOT NULL,
            published_date TEXT NOT NULL,
            category_id INTEGER NOT NULL,
            university_id INTEGER NOT NULL,
            added_at TEXT NOT NULL
        )""")
        for i, name in enumerate(CATEGORIES, 1):
            con.execute("INSERT OR IGNORE INTO news_categories VALUES (?,?)", (i, name))
        for i, name in enumerate(UNIVERSITIES, 1):
            con.execute("INSERT OR IGNORE INTO universities VALUES (?,?)", (i, name))


def init_users_db(path):
    with connect(path) as con:
        con.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT)")
        con.execute("""CREATE TABLE IF NOT EXISTS user_categories (
            user_id INTEGER NOT NULL,
            category_id INTEGER NOT NULL,
            PRIMARY KEY (user_id, category_id)
        )""")
        # Примерные пользователи добавляются только если база пока пустая.
        if con.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0:
            users = [
                (1, "Анна", "anna@example.com", [1, 9]),
                (2, "Иван", "ivan@example.com", [2, 4]),
                (3, "Мария", "maria@example.com", [3, 5, 8]),
                (4, "Дмитрий", "dmitry@example.com", [6, 7]),
                (5, "Екатерина", "ekaterina@example.com", [3, 9]),
            ]
            for uid, name, email, categories in users:
                con.execute("INSERT INTO users VALUES (?,?,?)", (uid, name, email))
                for cid in categories:
                    con.execute("INSERT INTO user_categories VALUES (?,?)", (uid, cid))


def save_news(path, records):
    new_ids = []
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with connect(path) as con:
        for item in records:
            link = (item.get("link") or "").strip()
            title = (item.get("title") or "Без заголовка").strip()
            if not link:
                continue
            category = item.get("category", "Без категории")
            if category not in CATEGORIES:
                category = "Без категории"
            university = item.get("university", "РАНХиГС")
            cat_id = con.execute("SELECT category_id FROM news_categories WHERE name=?", (category,)).fetchone()[0]
            uni_row = con.execute("SELECT university_id FROM universities WHERE name=?", (university,)).fetchone()
            if not uni_row:
                con.execute("INSERT INTO universities(name) VALUES (?)", (university,))
                uni_row = con.execute("SELECT university_id FROM universities WHERE name=?", (university,)).fetchone()
            cur = con.execute("""INSERT OR IGNORE INTO news
                (title, content, link, published_date, category_id, university_id, added_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (title, item.get("content", ""), link, normalize_date(item.get("published_date")), cat_id, uni_row[0], now))
            if cur.rowcount:
                new_ids.append(cur.lastrowid)
            else:
                # Обновляем категорию/дату уже известной новости, но не считаем её новой.
                con.execute("""UPDATE news SET title=?, content=?, published_date=?, category_id=?, university_id=? WHERE link=?""",
                    (title, item.get("content", ""), normalize_date(item.get("published_date")), cat_id, uni_row[0], link))
    return new_ids


def write_send_list(news_path, users_path, output_path, new_ids):
    matches = {}
    with connect(users_path) as users, connect(news_path) as news:
        user_rows = users.execute("SELECT id FROM users ORDER BY id").fetchall()
        for (uid,) in user_rows:
            categories = {row[0] for row in users.execute("SELECT category_id FROM user_categories WHERE user_id=?", (uid,))}
            ids = []
            for (news_id, category_id) in news.execute(
                "SELECT id, category_id FROM news WHERE id IN ({})".format(",".join("?" for _ in new_ids) or "NULL"), new_ids):
                if category_id in categories:
                    ids.append(news_id)
            if ids:
                matches[uid] = ids
    with open(output_path, "w", encoding="utf-8") as file:
        for uid, ids in matches.items():
            file.write(f"{uid}: {', '.join(map(str, ids))}\n")
