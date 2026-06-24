#!/bin/bash
# ExpertContentCoPilot - Script для быстрого запуска

set -e

echo "🚀 ExpertContentCoPilot - Запуск проекта"
echo ""

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if running from correct directory
if [ ! -d "expert-content-copilot" ]; then
    echo -e "${YELLOW}⚠️  Запустите скрипт из родительской директории${NC}"
    exit 1
fi

cd expert-content-copilot

echo -e "${BLUE}📁 Структура проекта:${NC}"
echo "   backend/  - FastAPI сервер"
echo "   frontend/ - React приложение"
echo "   docker/   - Docker конфигурация"
echo ""

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

echo -e "${BLUE}🔍 Проверка зависимостей...${NC}"

# Check Docker
if command_exists docker; then
    echo -e "${GREEN}✓ Docker установлен${NC}"
else
    echo -e "${YELLOW}⚠️  Docker не найден. Установите Docker Desktop.${NC}"
fi

# Check Python
if command_exists python3; then
    PYTHON_VERSION=$(python3 --version)
    echo -e "${GREEN}✓ $PYTHON_VERSION${NC}"
else
    echo -e "${YELLOW}⚠️  Python 3 не найден${NC}"
fi

# Check Node.js
if command_exists node; then
    NODE_VERSION=$(node --version)
    echo -e "${GREEN}✓ Node.js $NODE_VERSION${NC}"
else
    echo -e "${YELLOW}⚠️  Node.js не найден${NC}"
fi

echo ""
echo -e "${GREEN}============================================${NC}"
echo -e "${GREEN}  Варианты запуска:${NC}"
echo -e "${GREEN}============================================${NC}"
echo ""
echo -e "${BLUE}1️⃣  Docker Compose (рекомендуется):${NC}"
echo "    cd docker"
echo "    cp .env.example .env"
echo "    docker-compose up -d"
echo ""
echo -e "${BLUE}2️⃣  Локальная разработка (backend):${NC}"
echo "    cd backend"
echo "    python3 -m venv venv"
echo "    source venv/bin/activate"
echo "    pip install -r requirements.txt"
echo "    uvicorn app.main:app --reload"
echo ""
echo -e "${BLUE}3️⃣  Локальная разработка (frontend):${NC}"
echo "    cd frontend"
echo "    npm install"
echo "    npm run dev"
echo ""
echo -e "${YELLOW}📖 Полная документация в README.md${NC}"
echo ""
