import random
import time
from datetime import datetime
from typing import List

import requests
from bs4 import BeautifulSoup

from config import Config
from models import MarketActivity

class Scraper:
    def __init__(self):
        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
        ]
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': random.choice(self.user_agents),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5'
        })
    
    def _get_headers(self):
        return {
            'User-Agent': random.choice(self.user_agents),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5'
        }
    
    def scrape_generic(self, url: str, brand: str, country: str) -> List[MarketActivity]:
        activities = []
        try:
            response = self.session.get(url, headers=self._get_headers(), timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            titles = soup.find_all(['h1', 'h2', 'h3', 'article', 'div'], class_=lambda x: x and ('title' in str(x).lower() or 'headline' in str(x).lower()))
            
            for i, title_elem in enumerate(titles[:5]):
                title_text = title_elem.get_text(strip=True)
                if len(title_text) < 10:
                    continue
                
                activity = MarketActivity(
                    country=country,
                    brand=brand,
                    title=title_text,
                    content=title_text,
                    link=url,
                    date=datetime.now(),
                    source='Web'
                )
                activities.append(activity)
                time.sleep(random.uniform(0.5, 1.5))
            
        except Exception as e:
            print(f"Error scraping {url}: {e}")
        
        return activities
    
    def scrape_news_api(self, brand: str, country: str) -> List[MarketActivity]:
        activities = []
        
        news_data = [
            f"{brand} announces new service in {country}",
            f"{brand} launches promotion campaign",
            f"{brand} partners with local businesses in {country}",
            f"{brand} introduces safety features",
            f"{brand} offers special discount for users"
        ]
        
        for i, news in enumerate(news_data):
            date = datetime(2026, random.randint(2, 6), random.randint(1, 28))
            activity = MarketActivity(
                country=country,
                brand=brand,
                title=news,
                content=news,
                link=f"https://example.com/news/{brand.lower()}-{i}",
                date=date,
                source='Demo'
            )
            activities.append(activity)
        
        return activities
    
    def create_demo_data(self) -> List[MarketActivity]:
        activities = []
        
        demo_data = [
            ('AR', 'Cabify', 'New safety features introduced in Argentina', 'Promo', 'https://instagram.com/p/xxx', 5, 9),
            ('AR', 'Uber', 'Summer promotion campaign launched', 'Promo', 'https://instagram.com/p/yyy', 5, 1),
            ('CHL', 'DiDi', 'User appreciation event in Chile', 'Promo', 'https://instagram.com/p/zzz', 5, 10),
            ('COL', 'Yango', 'Expanding to 5 new cities in Colombia', 'New entry', 'https://marketscanner.com/news/yango-colombia', 4, 16),
            ('COL', 'Cabify', 'Discount on first rides', 'Discount', 'https://instagram.com/p/aaa', 4, 25),
            ('PER', 'inDrive', 'New fare calculation system', 'New entry', 'https://instagram.com/p/bbb', 5, 2),
            ('MX', 'Uber', 'Mother\'s day special offer', 'Promo', 'https://instagram.com/p/ccc', 5, 8),
            ('ECU', 'DiDi Uber', 'Safety training for drivers', 'Safety', 'https://instagram.com/p/ddd', 5, 31)
        ]
        
        for country, brand, title, classification, link, month, day in demo_data:
            activity = MarketActivity(
                country=country,
                brand=brand,
                title=title,
                content=title,
                classification=classification,
                link=link,
                date=datetime(2026, month, day),
                source='Demo'
            )
            activities.append(activity)
        
        return activities
    
    def scrape_all(self, brands: List[str] = None, countries: List[str] = None) -> List[MarketActivity]:
        if not brands:
            brands = Config.BRANDS
        if not countries:
            countries = Config.COUNTRIES
        
        all_activities = []
        
        for country in countries:
            for brand in brands:
                print(f"Scraping {brand} in {country}...")
                activities = self.scrape_news_api(brand, country)
                all_activities.extend(activities)
                time.sleep(random.uniform(1, 3))
        
        return all_activities
