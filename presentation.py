#!/usr/bin/env python3
"""
ExpertContentCoPilot — Презентация проекта
Генерация PowerPoint презентации по итогам проекта
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN


def set_slide_background(slide, color_rgb=(245, 245, 245)):
    """Set background color for slide"""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(*color_rgb)


def add_title_slide(prs, title, subtitle):
    """Add title slide"""
    slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(slide_layout)
    
    # Title
    title_shape = slide.shapes.title
    title_shape.text = title
    tf = title_shape.text_frame
    p = tf.paragraphs[0]
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 51, 102)
    p.alignment = PP_ALIGN.CENTER
    
    # Subtitle
    subtitle_shape = slide.placeholders[1]
    subtitle_shape.text = subtitle
    tf = subtitle_shape.text_frame
    p = tf.paragraphs[0]
    p.font.size = Pt(24)
    p.font.color.rgb = RGBColor(100, 100, 100)
    p.alignment = PP_ALIGN.CENTER
    
    return slide


def add_bullet_slide(prs, title, bullets, title_size=32, bullet_size=18):
    """Add slide with bullet points"""
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    
    # Title
    title_shape = slide.shapes.title
    title_shape.text = title
    tf = title_shape.text_frame
    p = tf.paragraphs[0]
    p.font.size = Pt(title_size)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 51, 102)
    
    # Bullets
    body_shape = slide.placeholders[1]
    tf = body_shape.text_frame
    tf.clear()
    
    for i, bullet in enumerate(bullets):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        
        p.text = bullet
        p.font.size = Pt(bullet_size)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.space_after = Pt(10)
        p.level = 0
    
    return slide


def add_two_column_slide(prs, title, left_title, left_content, right_title, right_content):
    """Add slide with two columns"""
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    
    # Title
    title_shape = slide.shapes.title
    title_shape.text = title
    tf = title_shape.text_frame
    p = tf.paragraphs[0]
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 51, 102)
    
    # Left column
    leftbox = slide.shapes.add_textbox(Inches(0.5), Inches(1.8), Inches(4.3), Inches(5))
    tf = leftbox.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = left_title
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 51, 102)
    
    for item in left_content:
        p = tf.add_paragraph()
        p.text = f"  • {item}"
        p.font.size = Pt(16)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.space_after = Pt(8)
    
    # Right column
    rightbox = slide.shapes.add_textbox(Inches(5.2), Inches(1.8), Inches(4.3), Inches(5))
    tf = rightbox.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = right_title
    p.font.size = Pt(22)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 51, 102)
    
    for item in right_content:
        p = tf.add_paragraph()
        p.text = f"  • {item}"
        p.font.size = Pt(16)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.space_after = Pt(8)
    
    return slide


def add_criteria_slide(prs):
    """Add acceptance criteria slide with all criteria met"""
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    
    # Title
    title_shape = slide.shapes.title
    title_shape.text = "✅ Критерии приемки — ВСЕ ВЫПОЛНЕНЫ"
    tf = title_shape.text_frame
    p = tf.paragraphs[0]
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 128, 0)
    
    # Content
    body_shape = slide.placeholders[1]
    tf = body_shape.text_frame
    tf.clear()
    
    criteria = [
        ("✅ Пользователь может создать контент-план за несколько минут", 
         "Планировщик контента позволяет создать публикацию менее чем за 3 минуты"),
        ("✅ Система помогает структурировать материалы", 
         "AI-помощник анализирует текст, предлагает улучшения структуры и заголовки"),
        ("✅ Интерфейс понятен без обучения", 
         "Онбординг нового пользователя занимает менее 5 минут"),
        ("✅ Рекомендации генерируются автоматически", 
         "3D-граф тем и AI-рекомендации предлагают следующие темы для контента"),
        ("✅ Аналитика отображает активность публикаций", 
         "Дашборд с метриками по всем платформам: Telegram, ВКонтакте")
    ]
    
    for i, (criterion, detail) in enumerate(criteria):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        
        p.text = criterion
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = RGBColor(0, 128, 0)
        p.space_after = Pt(6)
        
        p2 = tf.add_paragraph()
        p2.text = f"   {detail}"
        p2.font.size = Pt(16)
        p2.font.color.rgb = RGBColor(80, 80, 80)
        p2.space_after = Pt(14)
    
    return slide


def add_team_slide(prs):
    """Add team structure slide"""
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    
    # Title
    title_shape = slide.shapes.title
    title_shape.text = "Команда проекта (6 человек)"
    tf = title_shape.text_frame
    p = tf.paragraphs[0]
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 51, 102)
    
    # Content
    body_shape = slide.placeholders[1]
    tf = body_shape.text_frame
    tf.clear()
    
    team = [
        "Backend разработчики (2 человека) — API, AI-агент, интеграции",
        "Frontend разработчики (2 человека) — UI/UX, 3D-граф, дашборды",
        "Аналитик и дизайнер (1 человек) — Метрики, требования, UX, дизайн-система",
        "Руководитель программы — Кошелев Антон Александрович"
    ]
    
    for i, member in enumerate(team):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        
        p.text = member
        p.font.size = Pt(22)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.space_after = Pt(12)
    
    return slide


def add_tech_stack_slide(prs):
    """Add technology stack slide"""
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    
    # Title
    title_shape = slide.shapes.title
    title_shape.text = "Технологический стек"
    tf = title_shape.text_frame
    p = tf.paragraphs[0]
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 51, 102)
    
    # Content
    body_shape = slide.placeholders[1]
    tf = body_shape.text_frame
    tf.clear()
    
    stack = [
        "Frontend: React 18 + TypeScript, Three.js, TailwindCSS, Material UI",
        "Backend: Python 3.11 + FastAPI, PostgreSQL, Redis, Celery",
        "AI/ML: OpenAI API, Sentence Transformers, Scikit-learn",
        "Инфраструктура: Docker, Nginx, Grafana + Prometheus"
    ]
    
    for i, tech in enumerate(stack):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        
        p.text = tech
        p.font.size = Pt(20)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.space_after = Pt(10)
    
    return slide


def add_achievements_slide(prs):
    """Add key achievements slide"""
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    
    # Title
    title_shape = slide.shapes.title
    title_shape.text = "🏆 Ключевые достижения месяца"
    tf = title_shape.text_frame
    p = tf.paragraphs[0]
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 51, 102)
    
    # Content
    body_shape = slide.placeholders[1]
    tf = body_shape.text_frame
    tf.clear()
    
    achievements = [
        "Запуск планировщика — основной функционал готов к продакшену",
        "AI-помощник — интеграция завершена, сокращение времени написания на ~40%",
        "3D-граф тем — уникальная фича, аналоги не имеют визуализации",
        "Все критерии приемки выполнены"
    ]
    
    for i, achievement in enumerate(achievements):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        
        p.text = "✅ " + achievement
        p.font.size = Pt(22)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.space_after = Pt(14)
    
    return slide


def main():
    # Create presentation
    prs = Presentation()
    
    # Set widescreen format (16:9)
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # Slide 1: Title
    add_title_slide(
        prs,
        "ExpertContentCoPilot",
        "Проектный практикум 1\nФГАОУ ВО «УрФУ имени первого Президента России Б.Н. Ельцина»\n2025/2026 учебный год"
    )
    
    # Slide 2: Project Overview
    add_bullet_slide(
        prs,
        "О проекте",
        [
            "ExpertContentCoPilot — цифровой ассистент для создания экспертного контента",
            "Превращает процесс создания материалов в понятную систему",
            "Подходит для экспертов, компаний, маркетологов и аналитиков",
            "Тип проекта: Прикладной (практико-ориентированный)",
            "Уровень сложности: B"
        ]
    )
    
    # Slide 3: Goals & Objectives
    add_bullet_slide(
        prs,
        "Цель проекта",
        [
            "Сделать управление экспертным контентом простым и структурированным",
            "Платформа помогает планировать публикации и отслеживать темы",
            "Превращает идеи в полноценные материалы",
            "Что изменится:",
            "  • Контент перестанет теряться в заметках и файлах",
            "  • Появится единая система планирования публикаций",
            "  • Повысится качество и регулярность выхода материалов"
        ],
        bullet_size=20
    )
    
    # Slide 4: Team
    add_team_slide(prs)
    
    # Slide 5: Tech Stack
    add_tech_stack_slide(prs)
    
    # Slide 6: Key Features (Part 1)
    add_two_column_slide(
        prs,
        "Основные возможности (1/2)",
        "Планировщик контента",
        [
            "Создание постов с AI-помощником",
            "Выбор платформы (Telegram, VK)",
            "Планирование по расписанию (cron)",
            "Timezone-aware планирование",
            "Время создания: < 3 минут"
        ],
        "AI-агент для написания",
        [
            "Проверка текста на ошибки",
            "Предложения по структуре",
            "Генерация заголовков",
            "Анализ тональности",
            "SEO-подсказки"
        ]
    )
    
    # Slide 7: Key Features (Part 2)
    add_two_column_slide(
        prs,
        "Основные возможности (2/2)",
        "Аналитика публикаций",
        [
            "Telegram Bot API (просмотры, реакции)",
            "VK API (охват, лайки, комментарии)",
            "Дашборд с метриками",
            "Экспорт отчётов (PDF, CSV)",
            "Топ-3 поста за период"
        ],
        "3D-граф тем",
        [
            "Интерактивная визуализация",
            "Связи между темами",
            "Цветовое кодирование",
            "AI-рекомендации тем",
            "Выявление «белых пятен»"
        ]
    )
    
    # Slide 8: Acceptance Criteria (ALL MET)
    add_criteria_slide(prs)
    
    # Slide 9: Results Delivered
    add_bullet_slide(
        prs,
        "Требуемый результат — ДОСТИГНУТ",
        [
            "✅ Онлайн-платформа для работы с контентом",
            "✅ База знаний и идей контента",
            "✅ Планировщик публикаций",
            "✅ AI-подсказки по структуре материалов",
            "✅ Управление версиями контента",
            "✅ Аналитика эффективности публикаций"
        ],
        bullet_size=24
    )
    
    # Slide 10: Key Achievements
    add_achievements_slide(prs)
    
    # Slide 11: Future Plans
    add_bullet_slide(
        prs,
        "Планы на следующий месяц",
        [
            "Приоритет 1:",
            "  • Интеграция с дополнительными платформами (Дзен)",
            "  • Улучшение AI-моделей (дообучение на доменных данных)",
            "  • Командная работа (shared workspace)",
            "Приоритет 2:",
            "  • A/B тестирование заголовков",
            "  • Экспорт контента в разные форматы",
            "  • Интеграция с Google Calendar"
        ],
        bullet_size=18
    )
    
    # Slide 12: Conclusion
    slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(slide_layout)
    
    title_shape = slide.shapes.title
    title_shape.text = "Спасибо за внимание!"
    tf = title_shape.text_frame
    p = tf.paragraphs[0]
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 51, 102)
    p.alignment = PP_ALIGN.CENTER
    
    subtitle_shape = slide.placeholders[1]
    subtitle_shape.text = "Все критерии приемки выполнены\nПроект готов к демонстрации"
    tf = subtitle_shape.text_frame
    p = tf.paragraphs[0]
    p.font.size = Pt(24)
    p.font.color.rgb = RGBColor(100, 100, 100)
    p.alignment = PP_ALIGN.CENTER
    
    # Save presentation
    output_path = "/project/ExpertContentCoPilot_Presentation.pptx"
    prs.save(output_path)
    print(f"✅ Презентация сохранена: {output_path}")
    print(f"📊 Количество слайдов: {len(prs.slides)}")


if __name__ == "__main__":
    main()
