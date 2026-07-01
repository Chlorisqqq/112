import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
    OPENAI_BASE_URL = os.getenv('OPENAI_BASE_URL', 'https://api.openai.com/v1')
    
    DATA_DIR = 'data'
    EXPORT_DIR = 'exports'
    
    BRANDS = [
        'Cabify', 'DiDi', 'DiDi Uber', 'inDrive', 'Industry', 'Industry Uber', 'Uber', 'Yango'
    ]
    
    COUNTRIES = [
        'AR', 'CHL', 'COL', 'CR', 'DR', 'ECU', 'MX', 'PER'
    ]
    
    DATE_RANGE = {
        'start_month': 2,
        'end_month': 6,
        'year': 2026
    }
    
    CONTENT_CLASSIFICATIONS = [
        'Promo', 'Sale', 'Discount', 'New entry', 'Safety', 'Other'
    ]
