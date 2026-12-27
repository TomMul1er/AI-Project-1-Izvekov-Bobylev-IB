# ML-модель и FastAPI-сервис

## Запуск FastAPI и PostgreSQL

### 1. Получение проекта

Клонировать репозиторий:

```powershell
git clone https://github.com/TomMul1er/AI-Project-1-Izvekov-Bobylev-IB.git
```

Перейти в папку API:

```powershell
cd "AI-Project-1-Izvekov-Bobylev-IB\Predefence + 4 checkpoint\api"
```

### 2. Настройка окружения

Создать локальный файл настроек:

```powershell
Copy-Item .env.example .env
```

Открыть файл `.env` и изменить значения:

- POSTGRES_PASSWORD — пароль PostgreSQL;
- API_PASSWORD — пароль API;
- JWT_SECRET_KEY — ключ JWT.

Остальные настройки можно оставить без изменений.

### 3. Получение ML-модели

Обученная модель уже включена в репозиторий:

`models/air_quality_model.joblib`

Файл содержит обученную модель RandomForestClassifier и обученный Pipeline предварительной обработки признаков.

Модель автоматически копируется в Docker-образ при сборке через Dockerfile.

Дополнительно скачивать веса или обучать модель для запуска API не требуется.

### 4. Запуск приложения

Проверить конфигурацию Docker Compose:

```powershell
docker compose config -q
```

Собрать образ и запустить приложение вместе с базой данных:

```powershell
docker compose up --build -d
```

Проверить состояние контейнеров:

```powershell
docker compose ps
```

Должны работать два контейнера:

- air_quality_api — FastAPI и ML-модель;
- air_quality_db — PostgreSQL.

### 5. Документация API

После успешного запуска интерактивная документация Swagger доступна по адресу:

http://127.0.0.1:8000/docs

Проверка работоспособности:

`GET /health`

### 6. Пример запроса на предсказание

Метод: `POST /forward`

Пример команды для PowerShell:

```powershell
curl.exe --% -i -X POST "http://127.0.0.1:8000/forward" -H "Content-Type: application/json" -H "Accept: application/json" -d "{\"CO\":0.2,\"NO2\":15.0,\"O3\":50.0,\"PM10\":10.0,\"PM2.5\":5.0,\"SO2\":2.0,\"timestamp\":\"2024-01-01T00:00:00\"}"
```

Ожидаемый HTTP-статус:

`200 OK`

Пример ответа:

```json
{
  "prediction": "Удовлетворительное"
}
```

### 7. Остановка приложения

Остановить контейнеры:

```powershell
docker compose down
```

Данные PostgreSQL сохраняются в именованном Docker Volume `postgres_data`.

Для сохранения истории предсказаний не следует использовать параметр `-v` при остановке.

### 8. Авторизация

Для получения токена используется:

`POST /token`

Логин и пароль задаются в `.env`.

После получения JWT его необходимо передавать в заголовке:

```text
Authorization: Bearer <access_token>
```

Авторизация необходима для доступа к истории прогнозов и удаления записей.