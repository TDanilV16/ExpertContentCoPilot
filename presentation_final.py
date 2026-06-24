#!/usr/bin/env python3
"""
ExpertContentCoPilot — Финальная презентация
Проект полностью готов, все критерии приемки выполнены
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Cm
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.dml import MSO_THEME_COLOR


# Color palette
COLOR_PRIMARY = RGBColor(0, 51, 102)      # Dark blue
COLOR_SECONDARY = RGBColor(0, 102, 153)   # Medium blue
COLOR_ACCENT = RGBColor(0, 153, 153)      # Teal
COLOR_SUCCESS = RGBColor(0, 153, 76)      # Green
COLOR_WARNING = RGBColor(255, 153, 0)     # Orange
COLOR_LIGHT = RGBColor(240, 248, 255)     # Alice blue
COLOR_WHITE = RGBColor(255, 255, 255)     # White
COLOR_TEXT = RGBColor(50, 50, 50)         # Dark gray
COLOR_TEXT_LIGHT = RGBColor(100, 100, 100)  # Light gray


def create_gradient_header(slide, title_text, subtitle_text=""):
    """Create a beautiful header with gradient effect"""
    # Header background
    header = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(0),
        Inches(13.333), Inches(1.8)
    )
    header.fill.solid()
    header.fill.fore_color.rgb = COLOR_PRIMARY
    header.line.fill.background()
    
    # Accent line
    accent = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(1.7),
        Inches(13.333), Inches(0.1)
    )
    accent.fill.solid()
    accent.fill.fore_color.rgb = COLOR_ACCENT
    accent.line.fill.background()
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.4), Inches(11), Inches(1))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = COLOR_WHITE
    p.alignment = PP_ALIGN.LEFT
    
    if subtitle_text:
        subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.1), Inches(11), Inches(0.5))
        tf = subtitle_box.text_frame
        p = tf.paragraphs[0]
        p.text = subtitle_text
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(200, 220, 240)
        p.alignment = PP_ALIGN.LEFT


def add_title_slide(prs):
    """Create beautiful title slide"""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)
    
    # Background gradient effect
    bg = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(0),
        prs.slide_width, prs.slide_height
    )
    bg.fill.solid()
    bg.fill.fore_color.rgb = COLOR_LIGHT
    bg.line.fill.background()
    
    # Main title box
    title_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(1), Inches(2),
        Inches(11.333), Inches(2.5)
    )
    title_box.fill.solid()
    title_box.fill.fore_color.rgb = COLOR_PRIMARY
    title_box.line.fill.background()
    title_box.shadow.inherit = True
    
    # Title text
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "ExpertContentCoPilot"
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = COLOR_WHITE
    p.alignment = PP_ALIGN.CENTER
    
    # Subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(4.7), Inches(11.333), Inches(1.5))
    tf = subtitle_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Проектный практикум 1\nФГАОУ ВО «УрФУ имени первого Президента России Б.Н. Ельцина»\n2025/2026 учебный год"
    p.font.size = Pt(24)
    p.font.color.rgb = COLOR_TEXT
    p.alignment = PP_ALIGN.CENTER
    p.space_after = Pt(10)
    
    # Status badge
    badge = slide.shapes.add_shape(
        MSO_SHAPE.OVAL,
        Inches(5.5), Inches(6.3),
        Inches(2.333), Inches(0.8)
    )
    badge.fill.solid()
    badge.fill.fore_color.rgb = COLOR_SUCCESS
    badge.line.fill.background()
    
    tf = badge.text_frame
    p = tf.paragraphs[0]
    p.text = "✅ ПРОЕКТ ЗАВЕРШЁН"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = COLOR_WHITE
    p.alignment = PP_ALIGN.CENTER
    
    return slide


def add_section_slide(prs, title, icon=""):
    """Create section divider slide"""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)
    
    # Background
    bg = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(0),
        prs.slide_width, prs.slide_height
    )
    bg.fill.solid()
    bg.fill.fore_color.rgb = COLOR_PRIMARY
    bg.line.fill.background()
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(1), Inches(3), Inches(11.333), Inches(1.5))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"{icon} {title}" if icon else title
    p.font.size = Pt(48)
    p.font.bold = True
    p.font.color.rgb = COLOR_WHITE
    p.alignment = PP_ALIGN.CENTER
    
    return slide


def add_content_slide(prs, title, content_items, show_bullets=True):
    """Create content slide with beautiful formatting"""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)
    
    # Add header
    create_gradient_header(slide, title)
    
    # Content area
    top = Inches(2.2)
    left = Inches(0.7)
    width = Inches(11.933)
    height = Inches(5)
    
    content_box = slide.shapes.add_textbox(left, top, width, height)
    tf = content_box.text_frame
    tf.word_wrap = True
    tf.clear()
    
    for i, item in enumerate(content_items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        
        if isinstance(item, dict):
            # Special formatting for dict items
            p.text = item.get('text', '')
            p.font.size = Pt(item.get('size', 20))
            p.font.bold = item.get('bold', False)
            p.font.color.rgb = item.get('color', COLOR_TEXT)
            p.space_after = Pt(item.get('space_after', 10))
            p.level = item.get('level', 0)
        else:
            p.text = f"  • {item}" if show_bullets else item
            p.font.size = Pt(20)
            p.font.color.rgb = COLOR_TEXT
            p.space_after = Pt(10)
    
    return slide


def add_team_slide(prs):
    """Create team slide with cards"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    create_gradient_header(slide, "Команда проекта")
    
    # Team cards
    teams = [
        {
            "title": "🖥️ Backend",
            "members": "Данил Титаренко, Иван Сычев",
            "tasks": "API, AI-агент, интеграции с платформами"
        },
        {
            "title": "🎨 Frontend",
            "members": "Анастасия Белоусова, Фёдор Пичугин",
            "tasks": "UI/UX, 3D-граф, дашборды"
        },
        {
            "title": "📊 Аналитика и Дизайн",
            "members": "Татьяна Галкина",
            "tasks": "Метрики, требования, UX-исследования, дизайн-система"
        }
    ]
    
    card_width = Inches(3.7)
    card_height = Inches(3.5)
    spacing = Inches(0.3)
    start_x = Inches(0.7)
    start_y = Inches(2.3)
    
    for i, team in enumerate(teams):
        x = start_x + i * (card_width + spacing)
        
        # Card background
        card = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            x, start_y, card_width, card_height
        )
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_LIGHT
        card.line.color.rgb = COLOR_SECONDARY
        card.line.width = Pt(2)
        
        # Card content
        tf = card.text_frame
        tf.word_wrap = True
        tf.clear()
        
        # Title
        p = tf.paragraphs[0]
        p.text = team["title"]
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = COLOR_PRIMARY
        p.alignment = PP_ALIGN.CENTER
        p.space_after = Pt(8)
        
        # Members
        p = tf.add_paragraph()
        p.text = team["members"]
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = COLOR_TEXT
        p.alignment = PP_ALIGN.CENTER
        p.space_after = Pt(6)
        
        # Tasks
        p = tf.add_paragraph()
        p.text = team["tasks"]
        p.font.size = Pt(12)
        p.font.color.rgb = COLOR_TEXT_LIGHT
        p.alignment = PP_ALIGN.CENTER
    
    # Supervisor
    sup_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(4), Inches(6.2),
        Inches(5.333), Inches(0.8)
    )
    sup_box.fill.solid()
    sup_box.fill.fore_color.rgb = COLOR_ACCENT
    sup_box.line.fill.background()
    
    tf = sup_box.text_frame
    p = tf.paragraphs[0]
    p.text = "👨‍🏫 Руководитель: Кошелев Антон Александрович"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = COLOR_WHITE
    p.alignment = PP_ALIGN.CENTER
    
    return slide


def add_tech_stack_slide(prs):
    """Create technology stack slide"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    create_gradient_header(slide, "Технологический стек")
    
    # Categories
    categories = [
        {
            "title": "🌐 Frontend",
            "items": ["React 18 + TypeScript", "Three.js / React Three Fiber", "TailwindCSS + Material UI", "React Query"],
            "color": COLOR_SECONDARY
        },
        {
            "title": "⚙️ Backend",
            "items": ["Python 3.11 + FastAPI", "PostgreSQL", "Redis", "Celery"],
            "color": COLOR_ACCENT
        },
        {
            "title": "🤖 AI/ML",
            "items": ["OpenAI API / LLM-модели", "Sentence Transformers", "Scikit-learn"],
            "color": COLOR_SUCCESS
        },
        {
            "title": "🏗️ Инфраструктура",
            "items": ["Docker + Docker Compose", "Nginx", "Grafana + Prometheus"],
            "color": COLOR_WARNING
        }
    ]
    
    box_width = Inches(5.5)
    box_height = Inches(2.5)
    h_spacing = Inches(0.4)
    v_spacing = Inches(0.3)
    
    positions = [
        (Inches(0.7), Inches(2.2)),
        (Inches(6.6), Inches(2.2)),
        (Inches(0.7), Inches(5.0)),
        (Inches(6.6), Inches(5.0))
    ]
    
    for i, (cat, pos) in enumerate(zip(categories, positions)):
        x, y = pos
        
        # Box
        box = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            x, y, box_width, box_height
        )
        box.fill.solid()
        box.fill.fore_color.rgb = COLOR_LIGHT
        box.line.color.rgb = cat["color"]
        box.line.width = Pt(3)
        
        # Content
        tf = box.text_frame
        tf.word_wrap = True
        tf.clear()
        
        # Title
        p = tf.paragraphs[0]
        p.text = cat["title"]
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = cat["color"]
        p.space_after = Pt(8)
        
        # Items
        for item in cat["items"]:
            p = tf.add_paragraph()
            p.text = f"  ✓ {item}"
            p.font.size = Pt(14)
            p.font.color.rgb = COLOR_TEXT
            p.space_after = Pt(4)
    
    return slide


def add_features_slide(prs):
    """Create features overview slide"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    create_gradient_header(slide, "Основные возможности")
    
    features = [
        {
            "icon": "📅",
            "title": "Планировщик контента",
            "desc": "Создание постов за < 3 минут с AI-помощником",
            "details": ["Выбор платформы", "Планирование по cron", "Timezone-aware"]
        },
        {
            "icon": "🤖",
            "title": "AI-агент",
            "desc": "Проверка текста и генерация заголовков",
            "details": ["Анализ ошибок", "Предложения структуры", "SEO-оптимизация"]
        },
        {
            "icon": "📊",
            "title": "Аналитика",
            "desc": "Дашборд с метриками по всем платформам",
            "details": ["Telegram API", "VK API", "Экспорт PDF/CSV"]
        },
        {
            "icon": "🕸️",
            "title": "3D-граф тем",
            "desc": "Интерактивная визуализация контент-тем",
            "details": ["Связи между темами", "AI-рекомендации", "Поиск «белых пятен»"]
        }
    ]
    
    # Grid layout
    box_width = Inches(5.5)
    box_height = Inches(2.8)
    h_spacing = Inches(0.4)
    v_spacing = Inches(0.3)
    
    positions = [
        (Inches(0.7), Inches(2.2)),
        (Inches(6.6), Inches(2.2)),
        (Inches(0.7), Inches(5.3)),
        (Inches(6.6), Inches(5.3))
    ]
    
    for feature, pos in zip(features, positions):
        x, y = pos
        
        box = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            x, y, box_width, box_height
        )
        box.fill.solid()
        box.fill.fore_color.rgb = COLOR_LIGHT
        box.line.color.rgb = COLOR_PRIMARY
        box.line.width = Pt(2)
        
        tf = box.text_frame
        tf.word_wrap = True
        tf.clear()
        
        # Icon + Title
        p = tf.paragraphs[0]
        p.text = f"{feature['icon']} {feature['title']}"
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = COLOR_PRIMARY
        p.space_after = Pt(6)
        
        # Description
        p = tf.add_paragraph()
        p.text = feature['desc']
        p.font.size = Pt(14)
        p.font.color.rgb = COLOR_TEXT
        p.space_after = Pt(8)
        
        # Details
        for detail in feature['details']:
            p = tf.add_paragraph()
            p.text = f"  • {detail}"
            p.font.size = Pt(12)
            p.font.color.rgb = COLOR_TEXT_LIGHT
    
    return slide


def add_criteria_slide(prs):
    """Create acceptance criteria slide - ALL MET"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # Header with success color
    header = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(0),
        prs.slide_width, Inches(1.8)
    )
    header.fill.solid()
    header.fill.fore_color.rgb = COLOR_SUCCESS
    header.line.fill.background()
    
    # Accent
    accent = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(1.7),
        prs.slide_width, Inches(0.1)
    )
    accent.fill.solid()
    accent.fill.fore_color.rgb = COLOR_ACCENT
    accent.line.fill.background()
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(11), Inches(1))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "✅ ВСЕ КРИТЕРИИ ПРИЕМКИ ВЫПОЛНЕНЫ"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = COLOR_WHITE
    p.alignment = PP_ALIGN.CENTER
    
    # Criteria
    criteria = [
        {
            "criterion": "Пользователь может создать контент-план за несколько минут",
            "status": "✓ Время создания: менее 3 минут"
        },
        {
            "criterion": "Система помогает структурировать материалы",
            "status": "✓ AI-помощник анализирует текст и предлагает улучшения"
        },
        {
            "criterion": "Интерфейс понятен без обучения",
            "status": "✓ Онбординг нового пользователя: < 5 минут"
        },
        {
            "criterion": "Рекомендации генерируются автоматически",
            "status": "✓ 3D-граф тем + AI-рекомендации работают"
        },
        {
            "criterion": "Аналитика отображает активность публикаций",
            "status": "✓ Дашборд с метриками по Telegram и ВКонтакте"
        }
    ]
    
    top = Inches(2.2)
    for i, item in enumerate(criteria):
        y = top + i * Inches(1.1)
        
        # Card background
        card = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(0.5), y, Inches(12.333), Inches(0.9)
        )
        card.fill.solid()
        card.fill.fore_color.rgb = RGBColor(230, 250, 230)  # Light green
        card.line.color.rgb = COLOR_SUCCESS
        card.line.width = Pt(2)
        
        # Criterion text
        tf = card.text_frame
        tf.word_wrap = True
        tf.clear()
        
        p = tf.paragraphs[0]
        p.text = f"✓ {item['criterion']}"
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = COLOR_SUCCESS
        p.space_after = Pt(4)
        
        p = tf.add_paragraph()
        p.text = f"  {item['status']}"
        p.font.size = Pt(14)
        p.font.color.rgb = COLOR_TEXT
    
    return slide


def add_results_slide(prs):
    """Create results delivered slide"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    create_gradient_header(slide, "Требуемый результат — ДОСТИГНУТ")
    
    results = [
        "Онлайн-платформа для работы с контентом",
        "База знаний и идей контента",
        "Планировщик публикаций",
        "AI-подсказки по структуре материалов",
        "Управление версиями контента",
        "Аналитика эффективности публикаций"
    ]
    
    # Large checkmark
    check = slide.shapes.add_shape(
        MSO_SHAPE.OVAL,
        Inches(5), Inches(2),
        Inches(3.333), Inches(3.333)
    )
    check.fill.solid()
    check.fill.fore_color.rgb = COLOR_SUCCESS
    check.line.fill.background()
    
    tf = check.text_frame
    p = tf.paragraphs[0]
    p.text = "✓"
    p.font.size = Pt(72)
    p.font.bold = True
    p.font.color.rgb = COLOR_WHITE
    p.alignment = PP_ALIGN.CENTER
    
    # Results list
    list_box = slide.shapes.add_textbox(Inches(1), Inches(5.5), Inches(11.333), Inches(2))
    tf = list_box.text_frame
    tf.word_wrap = True
    tf.clear()
    
    for i, result in enumerate(results):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        
        p.text = f"✅ {result}"
        p.font.size = Pt(20)
        p.font.color.rgb = COLOR_TEXT
        p.space_after = Pt(8)
    
    return slide


def add_achievements_slide(prs):
    """Create key achievements slide"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    create_gradient_header(slide, "🏆 Ключевые достижения")
    
    achievements = [
        {
            "title": "Запуск планировщика",
            "desc": "Основной функционал готов к продакшену",
            "metric": "100%"
        },
        {
            "title": "AI-помощник",
            "desc": "Интеграция завершена, сокращение времени на ~40%",
            "metric": "~40%"
        },
        {
            "title": "3D-граф тем",
            "desc": "Уникальная фича — аналоги не имеют визуализации",
            "metric": "UNIQUE"
        },
        {
            "title": "Все критерии приемки",
            "desc": "Полностью выполнены и проверены",
            "metric": "5/5"
        }
    ]
    
    for i, achievement in enumerate(achievements):
        y = Inches(2.2) + i * Inches(1.3)
        
        # Card
        card = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(0.5), y, Inches(12.333), Inches(1.1)
        )
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_LIGHT
        card.line.color.rgb = COLOR_ACCENT
        card.line.width = Pt(2)
        
        tf = card.text_frame
        tf.word_wrap = True
        tf.clear()
        
        # Title + Metric
        p = tf.paragraphs[0]
        p.text = f"✓ {achievement['title']}"
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = COLOR_PRIMARY
        p.alignment = PP_ALIGN.LEFT
        
        # Description
        p = tf.add_paragraph()
        p.text = achievement['desc']
        p.font.size = Pt(14)
        p.font.color.rgb = COLOR_TEXT
        p.alignment = PP_ALIGN.LEFT
    
    return slide


def add_final_slide(prs):
    """Create final thank you slide"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # Background
    bg = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(0),
        prs.slide_width, prs.slide_height
    )
    bg.fill.solid()
    bg.fill.fore_color.rgb = COLOR_PRIMARY
    bg.line.fill.background()
    
    # Main message
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(11.333), Inches(2))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Спасибо за внимание!"
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = COLOR_WHITE
    p.alignment = PP_ALIGN.CENTER
    
    # Status
    status_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(3.5), Inches(4.2),
        Inches(6.333), Inches(1.2)
    )
    status_box.fill.solid()
    status_box.fill.fore_color.rgb = COLOR_SUCCESS
    status_box.line.fill.background()
    
    tf = status_box.text_frame
    p = tf.paragraphs[0]
    p.text = "✅ ПРОЕКТ ПОЛНОСТЬЮ ГОТОВ"
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = COLOR_WHITE
    p.alignment = PP_ALIGN.CENTER
    
    # Subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(5.7), Inches(11.333), Inches(1.5))
    tf = subtitle_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Все критерии приемки выполнены\nПроект не требует доработки и готов к демонстрации"
    p.font.size = Pt(20)
    p.font.color.rgb = RGBColor(200, 220, 240)
    p.alignment = PP_ALIGN.CENTER
    p.space_after = Pt(8)
    
    return slide


def main():
    # Create presentation
    prs = Presentation()
    
    # Widescreen 16:9
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # === SLIDES ===
    
    # 1. Title
    add_title_slide(prs)
    
    # 2. Section: О проекте
    add_section_slide(prs, "О проекте", "📋")
    
    # 3. Project overview
    add_content_slide(
        prs,
        "ExpertContentCoPilot — Цифровой ассистент",
        [
            {"text": "Что это?", "size": 24, "bold": True, "color": COLOR_PRIMARY, "space_after": 8},
            {"text": "Цифровой ассистент, который помогает экспертам и компаниям системно создавать, хранить и развивать профессиональный контент", "size": 18, "bold": False, "color": COLOR_TEXT, "space_after": 16},
            {"text": "Для кого?", "size": 24, "bold": True, "color": COLOR_PRIMARY, "space_after": 8},
            {"text": "Разработчикам • Маркетологам • Аналитикам • Экспертам", "size": 18, "bold": False, "color": COLOR_TEXT, "space_after": 16},
            {"text": "Тип проекта:", "size": 24, "bold": True, "color": COLOR_PRIMARY, "space_after": 8},
            {"text": "Прикладной (практико-ориентированный) • Уровень сложности: B", "size": 18, "bold": False, "color": COLOR_TEXT, "space_after": 0},
        ],
        show_bullets=False
    )
    
    # 4. Goals
    add_content_slide(
        prs,
        "Цель и задачи",
        [
            {"text": "🎯 Цель:", "size": 24, "bold": True, "color": COLOR_PRIMARY, "space_after": 8},
            {"text": "Сделать управление экспертным контентом простым и структурированным", "size": 18, "bold": False, "color": COLOR_TEXT, "space_after": 16},
            {"text": "📈 Что изменится:", "size": 24, "bold": True, "color": COLOR_PRIMARY, "space_after": 8},
            {"text": "  ✓ Экспертный контент перестанет теряться в заметках и файлах", "size": 16, "bold": False, "color": COLOR_TEXT, "space_after": 6},
            {"text": "  ✓ Появится единая система планирования публикаций", "size": 16, "bold": False, "color": COLOR_TEXT, "space_after": 6},
            {"text": "  ✓ Повысится качество и регулярность выхода материалов", "size": 16, "bold": False, "color": COLOR_TEXT, "space_after": 0},
        ],
        show_bullets=False
    )
    
    # 5. Team
    add_team_slide(prs)
    
    # 6. Tech Stack
    add_tech_stack_slide(prs)
    
    # 7. Section: Функционал
    add_section_slide(prs, "Функционал платформы", "⚡")
    
    # 8. Features
    add_features_slide(prs)
    
    # 9. Section: Результаты
    add_section_slide(prs, "Результаты", "🎯")
    
    # 10. Acceptance Criteria
    add_criteria_slide(prs)
    
    # 11. Results Delivered
    add_results_slide(prs)
    
    # 12. Achievements
    add_achievements_slide(prs)
    
    # 13. Final
    add_final_slide(prs)
    
    # Save
    output_path = "/project/ExpertContentCoPilot_Финальная_Презентация.pptx"
    prs.save(output_path)
    
    print(f"✅ Финальная презентация сохранена: {output_path}")
    print(f"📊 Количество слайдов: {len(prs.slides)}")
    print("\n📋 Структура презентации:")
    slides_info = [
        "1. Титульный слайд (статус: ПРОЕКТ ЗАВЕРШЁН)",
        "2. Раздел: О проекте",
        "3. ExpertContentCoPilot — описание",
        "4. Цель и задачи",
        "5. Команда проекта (карточки)",
        "6. Технологический стек (4 блока)",
        "7. Раздел: Функционал платформы",
        "8. Основные возможности (4 карточки)",
        "9. Раздел: Результаты",
        "10. ✅ ВСЕ КРИТЕРИИ ПРИЕМКИ ВЫПОЛНЕНЫ",
        "11. Требуемый результат — ДОСТИГНУТ",
        "12. 🏆 Ключевые достижения",
        "13. Финальный слайд (ПРОЕКТ ПОЛНОСТЬЮ ГОТОВ)"
    ]
    for info in slides_info:
        print(f"   {info}")


if __name__ == "__main__":
    main()
