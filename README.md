## Запуск

```
python -m venv .venv
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata demo
python manage.py runserver
```

## Ручки

- `GET /api/addresses/` список адресов
- `GET /api/addresses/{id}/` один адрес

Пример ответа:
```json
{"id": 1, "city": "Вологда", "address": "ул. Гончарная", "house_number": "4а",
 "full_address": "г. Вологда, ул. Гончарная, д. 4а"}
```