## Запуск

```
python -m venv .venv
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata demo
python manage.py runserver
```

## Ручки http://127.0.0.1:8000/api/addresses/

- `GET /api/addresses/` список адресов
<img width="1483" height="987" alt="image" src="https://github.com/user-attachments/assets/51518282-c91c-45bd-94e5-8daf8826128f" />
- `GET /api/addresses/{id}/` один адрес
<img width="1535" height="580" alt="image" src="https://github.com/user-attachments/assets/daf5256b-8e81-48bb-a632-492ca339252a" />

Пример ответа:
```json
{"id": 1, "city": "Вологда", "address": "ул. Гончарная", "house_number": "4а",
 "full_address": "г. Вологда, ул. Гончарная, д. 4а"}
```
