# 🚀 Как запустить проект ExpertContentCoPilot

## Быстрый старт через Docker (рекомендуется)

### Шаг 1: Перейдите в директорию docker
```bash
cd expert-content-copilot/docker
```

### Шаг 2: Создайте файл окружения
```bash
cp .env.example .env
```

### Шаг 3: Запустите все сервисы
```bash
docker-compose up -d
```

### Шаг 4: Откройте в браузере
- **Frontend (сайт):** http://localhost:3000
- **Backend API:** http://localhost:8000
- **API Документация:** http://localhost:8000/docs
- **Nginx (единая точка):** http://localhost:80

---

## Локальная разработка (без Docker)

### Backend

```bash
cd expert-content-copilot/backend

# Создайте виртуальное окружение
python3 -m venv venv

# Активируйте (macOS/Linux)
source venv/bin/activate

# Активируйте (Windows)
# venv\Scripts\activate

# Установите зависимости
pip install -r requirements.txt

# Запустите сервер разработки
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**API Документация:** http://localhost:8000/docs

---

### Frontend

```bash
cd expert-content-copilot/frontend

# Установите зависимости
npm install

# Запустите dev-сервер
npm run dev
```

**Сайт:** http://localhost:3000

---

## Проверка работы

1. **Откройте http://localhost:3000** (или http://localhost:80 для nginx)
2. **Навигация:**
   - Дашборд — общая статистика
   - Посты — создание и управление постами
   - Идеи — база идей контента
   - Граф тем — 3D-визуализация тем
   - Аналитика — метрики публикаций

3. **Создайте первый пост:**
   - Нажмите "Создать пост"
   - Введите заголовок и содержание
   - Выберите платформу
   - Нажмите "Создать"

4. **AI-анализ:**
   - Нажмите на иконку ✨ у поста
   - Получите рекомендации по улучшению

---

## Остановка сервисов

### Docker
```bash
cd expert-content-copilot/docker
docker-compose down
```

### Локально
- Backend: `Ctrl+C` в терминале
- Frontend: `Ctrl+C` в терминале

---

## Troubleshooting

### Ошибка подключения к базе данных
```bash
# Убедитесь, что PostgreSQL запущен
docker-compose ps
# Или проверьте локальный сервер
```

### Ошибка npm install
```bash
# Очистите кэш
npm cache clean --force
rm -rf node_modules package-lock.json
npm install
```

### Порт занят
```bash
# Найдите процесс
lsof -i :8000  # или :3000

# Завершите процесс
kill -9 <PID>
```

---

## Контакты

**Проект:** ExpertContentCoPilot  
**Университет:** ФГАОУ ВО «УрФУ имени первого Президента России Б.Н. Ельцина»  
**Период:** Весенний семестр 2025/2026
