from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class MarketActivity:
    country: str
    brand: str
    title: str
    content: str
    summary_zh: Optional[str] = None
    classification: Optional[str] = None
    link: Optional[str] = None
    date: Optional[datetime] = None
    source: Optional[str] = None
    
    def to_dict(self):
        return {
            'Country': self.country,
            'Brand': self.brand,
            'Title/Content_文章标题': self.title,
            '内容小结（中文）': self.summary_zh or '',
            '内容分类': self.classification or '',
            'Link (Twitter, Instagram, facebook, 网页新闻...)': self.link or '',
            'Month': self.date.strftime('%b') if self.date else '',
            'Date': self.date.day if self.date else '',
            'Year': self.date.year if self.date else '',
            'Source': self.source or ''
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            country=data.get('Country', ''),
            brand=data.get('Brand', ''),
            title=data.get('Title/Content_文章标题', ''),
            content=data.get('content', ''),
            summary_zh=data.get('内容小结（中文）', ''),
            classification=data.get('内容分类', ''),
            link=data.get('Link (Twitter, Instagram, facebook, 网页新闻...)', ''),
            source=data.get('Source', '')
        )
