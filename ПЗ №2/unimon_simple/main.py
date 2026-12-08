"""Главный файл: запускает парсеры по расписанию."""
import importlib
import json
import logging
import time
from pathlib import Path
import db

BASE_DIR = Path(__file__).resolve().parent


def read_config():
    with open(BASE_DIR / "config.json", "r", encoding="utf-8") as file:
        return json.load(file)


def full_path(name):
    path = Path(name)
    return path if path.is_absolute() else BASE_DIR / path


def run_parsers(names):
    records = []
    for name in names:
        try:
            parser = importlib.import_module(name)
            news = parser.parse()
            records.extend(news)
            logging.info("%s: найдено %s новостей", name, len(news))
        except Exception as error:
            logging.exception("Ошибка парсера %s: %s", name, error)
    return records


def run_once(config):
    news_db = full_path(config["news_db"])
    users_db = full_path(config["users_db"])
    output = full_path(config["output_file"])
    db.init_news_db(news_db)
    db.init_users_db(users_db)
    records = run_parsers(config["parsers"])
    new_ids = db.save_news(news_db, records)
    db.write_send_list(news_db, users_db, output, new_ids)
    logging.info("Всего найдено: %s; новых добавлено: %s", len(records), len(new_ids))


def main():
    config = read_config()
    logging.basicConfig(filename=full_path(config.get("log_file", "monitor.log")),
                        level=logging.INFO, encoding="utf-8",
                        format="%(asctime)s %(levelname)s %(message)s")
    print("Мониторинг запущен. Первый сбор выполняется сразу.")
    try:
        while True:
            try:
                run_once(config)
            except Exception as error:
                logging.exception("Ошибка цикла: %s", error)
                print("Ошибка цикла. Подробности смотри в monitor.log")
            print(f"Следующая проверка через {config['interval_minutes']} мин.")
            time.sleep(config["interval_minutes"] * 60)
    except KeyboardInterrupt:
        print("Мониторинг остановлен.")


if __name__ == "__main__":
    main()
