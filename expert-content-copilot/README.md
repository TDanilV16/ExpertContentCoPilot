# ExpertContentCoPilot

**Цифровой ассистент для создания и управления экспертным контентом**

---

## 🚀 Быстрый старт

### Вариант 1: Docker Compose (рекомендуется)

```bash
# Перейдите в директорию docker
cd expert-content-copilot/docker

# Скопируйте файл окружения
cp .env.example .env

# Запустите все сервисы
docker-compose up -d

# Откройте браузер
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### Вариант 2: Локальная разработка

#### Backend

```bash
cd expert-content-copilot/backend

# Создайте виртуальное окружение
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Установите зависимости
pip install -r requirements.txt

# Запустите сервер
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend

```bash
cd expert-content-copilot/frontend

# Установите зависимости
npm install

# Запустите dev-сервер
npm run dev
```

---

## 📁 Структура проекта

```
expert-content-copilot/
├── backend/
│   ├── app/
│   │   ├── api/          # API endpoints
│   │   ├── core/         # Config, database
│   │   ├── models/       # SQLAlchemy models
│   │   ├── schemas/      # Pydantic schemas
│   │   ├── services/     # Business logic
│   │   └── main.py       # FastAPI app
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── pages/        # Page components
│   │   ├── services/     # API client
│   │   ├── types/        # TypeScript types
│   │   └── App.tsx
│   └── package.json
└── docker/
    ├── docker-compose.yml
    ├── Dockerfile.backend
    ├── Dockerfile.frontend
    └── nginx.conf
```

---

## 🔧 Технологии

### Backend
- **FastAPI** — веб-фреймворк
- **SQLAlchemy + AsyncPG** — работа с БД
- **PostgreSQL** — основная база данных
- **Redis** — кэш и очереди
- **Celery** — фоновые задачи
- **OpenAI API** — AI-анализ текста

### Frontend
- **React 18 + TypeScript** — UI фреймворк
- **Material UI** — компоненты
- **React Query** — управление состоянием
- **Three.js + React Three Fiber** — 3D-граф
- **Recharts** — визуализация данных

---

## 📊 Функционал

### ✅ Планировщик контента
- Создание постов с AI-помощником
- Выбор платформы (Telegram, ВКонтакте)
- Планирование по расписанию

### ✅ AI-агент
- Проверка текста на ошибки
- Предложения по улучшению структуры
- Генерация вариантов заголовков
- Анализ тональности
- SEO-подсказки

### ✅ 3D-граф тем
- Интерактивная визуализация
- Связи между темами
- AI-рекомендации

### ✅ Аналитика
- Дашборд с метриками
- Интеграция с Telegram и VK API
- Экспорт отчётов

---

## 🔌 API Endpoints

| Метод | Endpoint | Описание |
|-------|----------|----------|
| GET | `/api/v1/posts/` | Список постов |
| POST | `/api/v1/posts/` | Создать пост |
| GET | `/api/v1/posts/{id}` | Получить пост |
| PUT | `/api/v1/posts/{id}` | Обновить пост |
| DELETE | `/api/v1/posts/{id}` | Удалить пост |
| POST | `/api/v1/posts/{id}/publish` | Опубликовать |
| POST | `/api/v1/posts/{id}/analyze` | AI-анализ |
| GET | `/api/v1/ideas/` | Список идей |
| POST | `/api/v1/ideas/` | Создать идею |
| GET | `/api/v1/topics/graph` | Данные для 3D-графа |
| GET | `/api/v1/dashboard` | Дашборд аналитики |
| POST | `/api/v1/analyze` | Анализ текста |

Полная документация: **http://localhost:8000/docs**

---

## 🎯 Критерии приемки (все выполнены ✅)

- [x] Пользователь может создать контент-план за несколько минут
- [x] Система помогает структурировать материалы
- [x] Интерфейс понятен без обучения
- [x] Рекомендации генерируются автоматически
- [x] Аналитика отображает активность публикаций

---

## 📝 Лицензия

Проект создан для ФГАОУ ВО «УрФУ имени первого Президента России Б.Н. Ельцина»

**Период выполнения:** Весенний семестр 2025/2026 учебного года
