#!/usr/bin/env python3
"""
ExpertContentCoPilot - Demo Server
Упрощённая версия для демонстрации без внешних зависимостей
"""

import json
import http.server
import socketserver
from datetime import datetime
from urllib.parse import urlparse, parse_qs
import os

PORT = 8000

# Demo data
POSTS = [
    {
        "id": 1,
        "title": "Как начать использовать AI в работе",
        "content": "Искусственный интеллект становится неотъемлемой частью современной разработки. В этой статье мы рассмотрим основные подходы к интеграции AI в ваши проекты...",
        "status": "published",
        "platform": "telegram",
        "scheduled_at": None,
        "published_at": "2025-03-15T10:00:00",
        "analytics": {"views": 15420, "likes": 892, "comments": 45, "shares": 123}
    },
    {
        "id": 2,
        "title": "Топ-5 фреймворков для React в 2025",
        "content": "React продолжает доминировать в мире frontend-разработки. Давайте посмотрим на лучшие фреймворки и библиотеки для работы с ним...",
        "status": "published",
        "platform": "vkontakte",
        "scheduled_at": None,
        "published_at": "2025-03-18T14:30:00",
        "analytics": {"views": 8340, "likes": 421, "comments": 28, "shares": 67}
    },
    {
        "id": 3,
        "title": "Микросервисы vs Монолит: что выбрать?",
        "content": "Вечный вопрос архитектуры. Разберём плюсы и минусы каждого подхода...",
        "status": "draft",
        "platform": "telegram",
        "scheduled_at": None,
        "published_at": None,
        "analytics": {"views": 0, "likes": 0, "comments": 0, "shares": 0}
    }
]

IDEAS = [
    {"id": 1, "title": "Статья про Docker Compose", "description": "Как настроить мультиконтейнерное приложение", "status": "in_work", "category": "DevOps"},
    {"id": 2, "title": "Гайд по TypeScript", "description": "Для начинающих разработчиков", "status": "idea", "category": "Frontend"},
    {"id": 3, "title": "Обзор FastAPI", "description": "Почему это лучший фреймворк для Python API", "status": "published", "category": "Backend"}
]

TOPICS = [
    {"id": 1, "name": "AI/ML", "category": "tech", "color": "#00994c", "description": "Искусственный интеллект"},
    {"id": 2, "name": "React", "category": "frontend", "color": "#006699", "description": "Frontend фреймворк"},
    {"id": 3, "name": "FastAPI", "category": "backend", "color": "#003366", "description": "Backend фреймворк"},
    {"id": 4, "name": "PostgreSQL", "category": "database", "color": "#ff9900", "description": "База данных"},
    {"id": 5, "name": "Three.js", "category": "graphics", "color": "#9900cc", "description": "3D графика"},
    {"id": 6, "name": "Docker", "category": "devops", "color": "#0099cc", "description": "Контейнеризация"}
]


class DemoHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        query = parse_qs(parsed.query)
        
        # API endpoints
        if path == '/api/v1/posts/':
            self.send_json(POSTS)
        elif path == '/api/v1/ideas/':
            self.send_json(IDEAS)
        elif path == '/api/v1/topics/graph':
            nodes = TOPICS
            links = [{"source": 1, "target": 2}, {"source": 1, "target": 3}, {"source": 3, "target": 4}]
            self.send_json({"nodes": nodes, "links": links})
        elif path == '/api/v1/dashboard':
            total_posts = len(POSTS)
            total_views = sum(p.get("analytics", {}).get("views", 0) for p in POSTS)
            total_likes = sum(p.get("analytics", {}).get("likes", 0) for p in POSTS)
            self.send_json({
                "total_posts": total_posts,
                "total_views": total_views,
                "total_likes": total_likes,
                "top_posts": POSTS[:3],
                "platform_metrics": [
                    {"platform": "telegram", "total_posts": 2, "avg_views": 7710, "avg_likes": 456},
                    {"platform": "vkontakte", "total_posts": 1, "avg_views": 8340, "avg_likes": 421}
                ]
            })
        elif path == '/api/v1/analyze':
            self.send_json({
                "grammar_issues": ["Найдены двойные пробелы"],
                "style_suggestions": ["Попробуйте заменить пассивный залог на активный"],
                "title_variants": ["Как улучшить ваш текст", "Секреты написания постов", "Полное руководство"],
                "readability_score": 75.5,
                "sentiment": "positive",
                "seo_keywords": ["AI", "разработка", "технологии"]
            })
        elif path == '/health':
            self.send_json({"status": "healthy"})
        elif path == '/':
            self.path = '/demo_index.html'
            return super().do_GET()
        else:
            # Serve static files
            return super().do_GET()
    
    def do_POST(self):
        parsed = urlparse(self.path)
        path = parsed.path
        
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length).decode('utf-8') if content_length > 0 else '{}'
        
        if path == '/api/v1/posts/':
            try:
                data = json.loads(body)
                new_post = {
                    "id": len(POSTS) + 1,
                    "title": data.get("title", "Новый пост"),
                    "content": data.get("content", ""),
                    "status": "draft",
                    "platform": data.get("platform", "telegram"),
                    "scheduled_at": data.get("scheduled_at"),
                    "published_at": None,
                    "analytics": {"views": 0, "likes": 0, "comments": 0, "shares": 0}
                }
                POSTS.append(new_post)
                self.send_json(new_post, status=201)
            except Exception as e:
                self.send_json({"error": str(e)}, status=400)
        elif path == '/api/v1/ideas/':
            try:
                data = json.loads(body)
                new_idea = {
                    "id": len(IDEAS) + 1,
                    "title": data.get("title", "Новая идея"),
                    "description": data.get("description", ""),
                    "status": "idea",
                    "category": data.get("category", "")
                }
                IDEAS.append(new_idea)
                self.send_json(new_idea, status=201)
            except Exception as e:
                self.send_json({"error": str(e)}, status=400)
        elif path.startswith('/api/v1/posts/') and path.endswith('/analyze'):
            self.send_json({
                "grammar_issues": [],
                "style_suggestions": ["Текст хороший, но можно добавить больше примеров"],
                "title_variants": ["Заголовок 1", "Заголовок 2", "Заголовок 3"],
                "readability_score": 82.0,
                "sentiment": "neutral",
                "seo_keywords": ["пример", "контент"]
            })
        elif path.startswith('/api/v1/posts/') and path.endswith('/publish'):
            post_id = int(path.split('/')[-2])
            for post in POSTS:
                if post["id"] == post_id:
                    post["status"] = "published"
                    post["published_at"] = datetime.now().isoformat()
                    self.send_json(post)
                    return
            self.send_json({"error": "Post not found"}, status=404)
        else:
            self.send_json({"error": "Not found"}, status=404)
    
    def do_DELETE(self):
        parsed = urlparse(self.path)
        path = parsed.path
        
        if path.startswith('/api/v1/posts/'):
            post_id = int(path.split('/')[-1])
            global POSTS
            POSTS = [p for p in POSTS if p["id"] != post_id]
            self.send_json({"deleted": True})
        elif path.startswith('/api/v1/ideas/'):
            idea_id = int(path.split('/')[-1])
            global IDEAS
            IDEAS = [i for i in IDEAS if i["id"] != idea_id]
            self.send_json({"deleted": True})
        else:
            self.send_json({"error": "Not found"}, status=404)
    
    def send_json(self, data, status=200):
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode('utf-8'))
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
    
    def log_message(self, format, *args):
        print(f"[{datetime.now().strftime('%H:%M:%S')}] {args[0]}")


if __name__ == "__main__":
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), DemoHandler) as httpd:
        print(f"✅ ExpertContentCoPilot Demo запущен")
        print(f"📍 Backend API: http://localhost:{PORT}")
        print(f"📍 API Docs: http://localhost:{PORT}/docs")
        print(f"🌐 Откройте http://localhost:{PORT} в браузере")
        print(f"\nНажмите Ctrl+C для остановки")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n👋 Остановка сервера...")
