import openai
from typing import Optional, Tuple
from config import Config
from models import MarketActivity

class AISummarizer:
    def __init__(self):
        self.client = None
        if Config.OPENAI_API_KEY:
            self.client = openai.OpenAI(
                api_key=Config.OPENAI_API_KEY,
                base_url=Config.OPENAI_BASE_URL
            )
    
    def summarize(self, text: str, title: str = '') -> Tuple[str, str]:
        if not self.client:
            return self._fallback_summarize(text)
        
        try:
            prompt = f"""请将以下内容总结成简洁的中文（50-100字），同时判断内容分类（选择：Promo, Sale, Discount, New entry, Safety, Other）。

标题：{title}
内容：{text}

请按以下格式输出：
摘要：[你的中文摘要]
分类：[选择的分类]"""
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "你是一个专业的市场分析师，擅长将英文内容总结成中文并进行分类。"},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=500
            )
            
            result = response.choices[0].message.content.strip()
            
            summary = ''
            classification = ''
            
            for line in result.split('\n'):
                if line.startswith('摘要：'):
                    summary = line.replace('摘要：', '').strip()
                elif line.startswith('分类：'):
                    classification = line.replace('分类：', '').strip()
            
            if not classification:
                classification = 'Other'
            
            return summary, classification
            
        except Exception as e:
            print(f"AI总结失败: {e}")
            return self._fallback_summarize(text)
    
    def _fallback_summarize(self, text: str) -> Tuple[str, str]:
        words = text.split()
        if len(words) > 30:
            summary = ' '.join(words[:30]) + '...'
        else:
            summary = text
        
        text_lower = text.lower()
        classification = 'Other'
        
        if any(keyword in text_lower for keyword in ['promo', 'promotion', 'offer']):
            classification = 'Promo'
        elif any(keyword in text_lower for keyword in ['sale', 'sell']):
            classification = 'Sale'
        elif any(keyword in text_lower for keyword in ['discount', 'off', 'save']):
            classification = 'Discount'
        elif any(keyword in text_lower for keyword in ['new', 'launch', 'entry']):
            classification = 'New entry'
        elif any(keyword in text_lower for keyword in ['safety', 'secure', 'protect']):
            classification = 'Safety'
        
        return summary, classification
    
    def process_activity(self, activity: MarketActivity) -> MarketActivity:
        text_to_process = activity.content if activity.content else activity.title
        summary, classification = self.summarize(text_to_process, activity.title)
        activity.summary_zh = summary
        activity.classification = classification
        return activity
