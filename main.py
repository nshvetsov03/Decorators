# задание 1
import os
from datetime import datetime



def logger(old_function):
    def new_function(*args, **kwargs):
        now = datetime.now()
        name_function = old_function.__name__
        result = old_function(*args, **kwargs)

        with open('main.log', 'a', encoding='UTF-8') as f:
            f.write(f'{now} {name_function} {args} {kwargs} {result}\n')

        return result

    return new_function


def test_1():
    path = 'main.log'
    if os.path.exists(path):
        os.remove(path)

    @logger
    def hello_world():
        return 'Hello World'

    @logger
    def summator(a, b=0):
        return a + b

    @logger
    def div(a, b):
        return a / b

    assert 'Hello World' == hello_world(), "Функция возвращает 'Hello World'"
    result = summator(2, 2)
    assert isinstance(result, int), 'Должно вернуться целое число'
    assert result == 4, '2 + 2 = 4'
    result = div(6, 2)
    assert result == 3, '6 / 2 = 3'

    assert os.path.exists(path), 'файл main.log должен существовать'

    summator(4.3, b=2.2)
    summator(a=0, b=0)

    with open(path) as log_file:
        log_file_content = log_file.read()

    assert 'summator' in log_file_content, 'должно записаться имя функции'
    for item in (4.3, 2.2, 6.5):
        assert str(item) in log_file_content, f'{item} должен быть записан в файл'


if __name__ == '__main__':
    test_1()

# задание 2

import os
from datetime import datetime


def logger(path):
    def __logger(old_function):
        def new_function(*args, **kwargs):
            now = datetime.now()
            name_function = old_function.__name__
            result = old_function(*args, **kwargs)

            with open(path, 'a', encoding='UTF-8') as f:
                f.write(f'{now} {name_function} {args} {kwargs} {result}\n')

            return result

        return new_function

    return __logger


def test_2():
    paths = ('log_1.log', 'log_2.log', 'log_3.log')

    for path in paths:
        if os.path.exists(path):
            os.remove(path)

        @logger(path)
        def hello_world():
            return 'Hello World'

        @logger(path)
        def summator(a, b=0):
            return a + b

        @logger(path)
        def div(a, b):
            return a / b

        assert 'Hello World' == hello_world(), "Функция возвращает 'Hello World'"
        result = summator(2, 2)
        assert isinstance(result, int), 'Должно вернуться целое число'
        assert result == 4, '2 + 2 = 4'
        result = div(6, 2)
        assert result == 3, '6 / 2 = 3'
        summator(4.3, b=2.2)

    for path in paths:

        assert os.path.exists(path), f'файл {path} должен существовать'

        with open(path) as log_file:
            log_file_content = log_file.read()

        assert 'summator' in log_file_content, 'должно записаться имя функции'

        for item in (4.3, 2.2, 6.5):
            assert str(item) in log_file_content, f'{item} должен быть записан в файл'


if __name__ == '__main__':
    test_2()


# Задание 3

import requests
from bs4 import BeautifulSoup
import time
import random
from datetime import datetime

def logger(path):
    def __logger(old_function):
        def new_function(*args, **kwargs):
            now = datetime.now()
            name_function = old_function.__name__
            result = old_function(*args, **kwargs)

            with open(path, 'a', encoding='UTF-8') as f:
                f.write(f'{now} {name_function} {args} {kwargs} {result}\n')

            return result

        return new_function

    return __logger

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

USER_AGENT = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
              ' AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0'
              ' YaBrowser/25.12.0.0 Safari/537.36')

BASE_URL = 'https://habr.com/ru/articles/'
SITE_URL = 'https://habr.com'

HEADERS = {'User-Agent': USER_AGENT}

@logger('parser.log')
def fetch_page(url):
    """Загружает страницу по URL"""
    response = requests.get(url, headers=HEADERS)
    if response.status_code == 200:
        return response.text
    else:
        print(f'Ошибка загрузки: {response.status_code}')
        return None


@logger('parser.log')
def parse_articles(html):
    """Парсит список статей из HTML"""
    soup = BeautifulSoup(html, 'html.parser')
    return soup.find_all('article')


@logger('parser.log')
def extract_article_data(article):
    """Извлекает данные из одной статьи"""
    title_tag = article.find('a', class_='tm-title__link')
    title = title_tag.text.strip() if title_tag else 'N/A'
    link = title_tag.get('href') if title_tag else None

    date_tag = article.find('time')
    date = date_tag.text.strip() if date_tag else 'N/A'

    preview_tag = article.find('div',
                               class_='article-formatted-body article-formatted-body article-formatted-body_version-2')
    preview = preview_tag.text.strip() if preview_tag else ''

    return {
        'title': title,
        'link': link,
        'date': date,
        'preview': preview
    }

@logger('parser.log')
def check_keywords(text, keywords):
    """Проверяет наличие ключевых слов в тексте"""
    for word in keywords:
        if word.lower() in text.lower():
            return word
    return None

@logger('parser.log')
def main():
    """Основная функция парсера"""
    print('Загрузка страницы со статьями...')

    html = fetch_page(BASE_URL)
    if not html:
        return

    articles = parse_articles(html)
    print(f'Найдено статей: {len(articles)}')
    print('=' * 60)

    for article in articles:
        data = extract_article_data(article)

        if not data['link']:
            continue

        full_url = SITE_URL + data['link']

        found_word = check_keywords(data['preview'], KEYWORDS)

        if found_word:
            print(f"✅ {data['date']} – {data['title']} – {full_url}")

        time.sleep(random.uniform(0.5, 1.5))

    print('=' * 60)
    print('Программа завершена!')

if __name__ == '__main__':
    main()