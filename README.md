# Payouts API

Сервис для обработки заявок на выплаты с использованием Django, DRF и Celery + RabbitMQ.


## Установка и настройка

1. **Клонируйте репозиторий и перейдите в папку проекта:**
   ```bash
   git clone https://github.com/Suetosha/django-payouts.git
   cd django-payouts-api
   ```
   
2. **Настройте переменные окружения:**
   Создайте файл `.env` в корне проекта:
   ```bash
    DJANGO_SECRET_KEY='django-insecure-wkf!)dkw_(j6=v#7d_xpmhuut0ca==cs90n3lrhfdhd@hdr^no'
    
    DB_ENGINE=django.db.backends.postgresql
    DB_NAME=payouts
    DB_USER=postgres
    DB_PASSWORD=123
    DB_HOST=db
    DB_PORT=5432
    
    CELERY_BROKER_URL=amqp://guest:guest@rabbitmq:5672//
   ```
   
3. **Запустите проект:**
   ```bash
   docker-compose up --build
   ```


## Доступные эндпоинты (API)

**GET**  `/api/payouts/` Получить список всех заявок 

**POST** `/api/payouts/` Создать новую заявку 

**GET** `/api/payouts/{id}/` Получить детали конкретной заявки 

**PATCH** `/api/payouts/{id}/` Частично обновить заявку 

**DELETE** `/api/payouts/{id}/` Удалить заявку

### Пример тела запроса (POST)
```json
{
    "amount": "150.00",
    "currency": "USD",
    "recipient_details": "user@example.com",
    "description": "Оплата за услуги"
}
```


## Деплой в продакшн

Для запуска в реальной системе используется Docker Compose. 

Стек технологий: Nginx (веб-сервер), Gunicorn (WSGI), PostgreSQL, RabbitMQ и Celery.

Подготовка:
1. В .env установить DEBUG=False и сложный SECRET_KEY.
2. Прописать домен в ALLOWED_HOSTS.

Запуск:
Контейнеры запускаются в фоне (docker-compose up -d) с политикой автоматического перезапуска. Django должен запускаться через Gunicorn.