from typing import List, Optional
import re
from app.core.config import settings

try:
    from openai import AsyncOpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False


class AIService:
    """AI service for text analysis and content generation"""
    
    def __init__(self):
        if OPENAI_AVAILABLE and settings.OPENAI_API_KEY:
            self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        else:
            self.client = None
    
    async def analyze_text(self, text: str) -> dict:
        """Analyze text for grammar, style, and suggestions"""
        result = {
            "grammar_issues": [],
            "style_suggestions": [],
            "title_variants": [],
            "readability_score": 0.0,
            "sentiment": "neutral",
            "seo_keywords": []
        }
        
        # Basic text analysis (fallback without OpenAI)
        result["grammar_issues"] = self._check_grammar_basic(text)
        result["style_suggestions"] = self._check_style(text)
        result["title_variants"] = self._generate_titles(text)
        result["readability_score"] = self._calculate_readability(text)
        result["sentiment"] = self._analyze_sentiment(text)
        result["seo_keywords"] = self._extract_keywords(text)
        
        # Use OpenAI if available
        if self.client:
            try:
                ai_result = await self._analyze_with_openai(text)
                result.update(ai_result)
            except Exception:
                pass  # Use fallback results
        
        return result
    
    def _check_grammar_basic(self, text: str) -> List[str]:
        """Basic grammar checks"""
        issues = []
        
        # Check for double spaces
        if "  " in text:
            issues.append("Найдены двойные пробелы")
        
        # Check for missing capitalization at start
        sentences = re.split(r'[.!?]', text)
        for sentence in sentences:
            stripped = sentence.strip()
            if stripped and not stripped[0].isupper():
                issues.append("Предложение должно начинаться с заглавной буквы")
                break
        
        # Check for very long sentences
        for sentence in sentences:
            if len(sentence.split()) > 30:
                issues.append("Слишком длинное предложение (более 30 слов)")
                break
        
        return issues
    
    def _check_style(self, text: str) -> List[str]:
        """Style suggestions"""
        suggestions = []
        
        # Check passive voice indicators (Russian)
        passive_indicators = ["был", "была", "было", "были", "является"]
        for indicator in passive_indicators:
            if f" {indicator} " in text.lower():
                suggestions.append("Попробуйте заменить пассивный залог на активный")
                break
        
        # Check for word repetition
        words = text.lower().split()
        word_counts = {}
        for word in words:
            word = re.sub(r'[^\wа-яё]', '', word)
            if word:
                word_counts[word] = word_counts.get(word, 0) + 1
        
        for word, count in word_counts.items():
            if count > 5 and len(word) > 3:
                suggestions.append(f"Частое повторение слова '{word}' - рассмотрите синонимы")
                break
        
        # Check text length
        if len(text) < 100:
            suggestions.append("Текст довольно короткий для поста")
        
        return suggestions
    
    def _generate_titles(self, text: str) -> List[str]:
        """Generate title variants"""
        # Extract first sentence as base
        first_sentence = text.split('.')[0].strip()
        words = first_sentence.split()[:8]
        base_title = ' '.join(words)
        
        variants = [
            base_title,
            f"Как {base_title.lower()}",
            f"Почему {base_title.lower()}",
            f"Секреты: {base_title}",
            f"{base_title}: полное руководство"
        ]
        
        return variants[:5]
    
    def _calculate_readability(self, text: str) -> float:
        """Calculate readability score (0-100)"""
        sentences = len(re.split(r'[.!?]', text))
        words = len(text.split())
        avg_sentence_length = words / max(sentences, 1)
        
        # Simple readability formula
        score = 100 - (avg_sentence_length * 2)
        return max(0, min(100, score))
    
    def _analyze_sentiment(self, text: str) -> str:
        """Basic sentiment analysis"""
        positive_words = ["отличный", "хороший", "прекрасный", "замечательный", 
                         "успех", "радость", "счастье", "любовь", "победа"]
        negative_words = ["плохой", "ужасный", "страшный", "грустный", 
                         "провал", "горе", "печаль", "ненависть", "поражение"]
        
        text_lower = text.lower()
        pos_count = sum(1 for word in positive_words if word in text_lower)
        neg_count = sum(1 for word in negative_words if word in text_lower)
        
        if pos_count > neg_count:
            return "positive"
        elif neg_count > pos_count:
            return "negative"
        return "neutral"
    
    def _extract_keywords(self, text: str) -> List[str]:
        """Extract SEO keywords"""
        # Simple keyword extraction
        stop_words = {
            "и", "в", "во", "не", "что", "он", "на", "я", "с", "со", "как", 
            "а", "то", "все", "она", "так", "его", "но", "да", "ты", "к", "у",
            "же", "вы", "за", "бы", "по", "только", "ее", "мне", "было", "вот",
            "от", "меня", "еще", "нет", "о", "из", "ему", "теперь", "когда",
            "даже", "ну", "вдруг", "ли", "если", "уже", "или", "ни", "быть",
            "был", "него", "до", "вас", "нибудь", "опять", "уж", "вам", "ведь",
            "там", "потом", "себя", "ничего", "ей", "может", "они", "тут", "где"
        }
        
        words = text.lower().split()
        word_freq = {}
        
        for word in words:
            clean_word = re.sub(r'[^\wа-яё]', '', word)
            if clean_word and clean_word not in stop_words and len(clean_word) > 3:
                word_freq[clean_word] = word_freq.get(clean_word, 0) + 1
        
        # Sort by frequency
        sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
        return [word for word, _ in sorted_words[:10]]
    
    async def _analyze_with_openai(self, text: str) -> dict:
        """Analyze text using OpenAI"""
        if not self.client:
            return {}
        
        try:
            response = await self.client.chat.completions.create(
                model=settings.OPENAI_MODEL,
                messages=[
                    {
                        "role": "system",
                        "content": "Ты профессиональный редактор и SEO-специалист. Анализируй тексты для социальных сетей."
                    },
                    {
                        "role": "user",
                        "content": f"Проанализируй этот текст и верни JSON с полями: grammar_issues (array), style_suggestions (array), title_variants (array of 5), readability_score (0-100), sentiment (positive/negative/neutral), seo_keywords (array of 10):\n\n{text[:2000]}"
                    }
                ],
                max_tokens=1000,
                response_format={"type": "json_object"}
            )
            
            import json
            result = json.loads(response.choices[0].message.content)
            return result
        except Exception:
            return {}
    
    async def generate_content(self, prompt: str, context: Optional[str] = None) -> str:
        """Generate content based on prompt"""
        if not self.client:
            return self._generate_content_fallback(prompt, context)
        
        try:
            messages = [
                {
                    "role": "system",
                    "content": "Ты опытный контент-менеджер. Пиши engaging посты для социальных сетей."
                }
            ]
            
            if context:
                messages.append({
                    "role": "user",
                    "content": f"Контекст: {context}\n\nЗадание: {prompt}"
                })
            else:
                messages.append({
                    "role": "user",
                    "content": prompt
                })
            
            response = await self.client.chat.completions.create(
                model=settings.OPENAI_MODEL,
                messages=messages,
                max_tokens=500
            )
            
            return response.choices[0].message.content
        except Exception:
            return self._generate_content_fallback(prompt, context)
    
    def _generate_content_fallback(self, prompt: str, context: Optional[str] = None) -> str:
        """Fallback content generation"""
        return f"Сгенерированный контент на основе: {prompt[:100]}..."


ai_service = AIService()
