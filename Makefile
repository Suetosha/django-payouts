# Makefile для управления проектом через Docker Compose

# Переменные
DC = docker-compose
EXEC = $(DC) exec web
APP = payment


# Основные команды:

# Запуск всего проекта
up:
	$(DC) up -d --build

# Остановка контейнеров
down:
	$(DC) down

# Просмотр логов (Ctrl+C для выхода)
logs:
	$(DC) logs -f

# Перезапуск контейнеров
restart: down up

# Применить миграции
migrate:
	$(EXEC) python manage.py migrate

# Создать новые миграции
makemigrations:
	$(EXEC) python manage.py makemigrations

# Запуск тестов
test:
	$(EXEC) python manage.py test $(APP)

# Создать суперпользователя
superuser:
	$(EXEC) python manage.py createsuperuser
