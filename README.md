# Счётчик посещений

Веб-сервис на Flask + Redis, запускается в Docker Compose.
Студент: Провоторова Мария Александровна, номер по списку: 22.

## Требования
- Git
- Docker и Docker Compose

## Запуск
```
git clone <ссылка-на-репозиторий>
cd exam-<фамилия>
docker compose up --build -d
```
Откройте http://localhost:5000 — каждое обновление страницы увеличивает счётчик.

## Проверка сохранения данных
```
docker compose down
docker compose up -d
```
Счётчик продолжает с прежнего значения, потому что данные Redis лежат в именованном томе `redis_data` (включён AOF).

## Полезные команды
```
docker compose ps
docker compose logs
docker compose down
```
Не используйте `docker compose down -v`: это удалит том и обнулит счётчик.

## Скриншоты
До пересоздания контейнеров:

![До](screenshots/before.png)

После пересоздания контейнеров:

![После](screenshots/after.png)