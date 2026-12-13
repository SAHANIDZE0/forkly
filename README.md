# FORKLY — сайт отзывов о ресторанах

## Описание
Веб-приложение на Django, где пользователи добавляют рестораны, читают отзывы
и ставят оценки от 1 до 5 звёзд.

## Реализованные функции
- Регистрация, вход, выход, смена пароля, сброс пароля по email
- CRUD для ресторанов и отзывов (редактировать и удалять может только автор)
- Валидация форм с сообщениями об ошибках
- Поиск по названию, адресу и описанию; фильтр по кухне; сортировка
- Пагинация (6 ресторанов на страницу)
- Загрузка фотографий ресторанов
- Средний рейтинг и топ ресторанов на главной
- Bootstrap 5, тёмная тема
- Docker и docker-compose, тесты

## Технологии
Python 3.12, Django, SQLite, Bootstrap 5, Docker

## Локальный запуск
```bash
git clone <ссылка-на-репозиторий>
cd forkly
python -m venv venv
venv\Scripts\activate        # Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Сайт: http://127.0.0.1:8000. Админка: /admin/ (добавьте кухни).

## Запуск через Docker
```bash
docker-compose up --build
```

## Тесты
```bash
python manage.py test
```