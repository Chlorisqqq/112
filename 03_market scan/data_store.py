import pandas as pd
import os
from typing import List
from models import MarketActivity
from config import Config

class DataStore:
    def __init__(self):
        self.data_dir = Config.DATA_DIR
        self.export_dir = Config.EXPORT_DIR
        os.makedirs(self.data_dir, exist_ok=True)
        os.makedirs(self.export_dir, exist_ok=True)
        self.data_file = os.path.join(self.data_dir, 'market_activities.xlsx')
        self._activities: List[MarketActivity] = []
        self._load_data()
    
    def _load_data(self):
        if os.path.exists(self.data_file):
            try:
                df = pd.read_excel(self.data_file)
                for _, row in df.iterrows():
                    activity = MarketActivity(
                        country=row.get('Country', ''),
                        brand=row.get('Brand', ''),
                        title=row.get('Title/Content_文章标题', ''),
                        content=row.get('content', row.get('Title/Content_文章标题', '')),
                        summary_zh=row.get('内容小结（中文）', ''),
                        classification=row.get('内容分类', ''),
                        link=row.get('Link (Twitter, Instagram, facebook, 网页新闻...)', ''),
                        source=row.get('Source', '')
                    )
                    self._activities.append(activity)
            except Exception as e:
                print(f"Error loading data: {e}")
    
    def add_activity(self, activity: MarketActivity):
        self._activities.append(activity)
        self._save_data()
    
    def add_activities(self, activities: List[MarketActivity]):
        self._activities.extend(activities)
        self._save_data()
    
    def _save_data(self):
        df = pd.DataFrame([a.to_dict() for a in self._activities])
        df.to_excel(self.data_file, index=False)
    
    def get_all_activities(self) -> List[MarketActivity]:
        return self._activities
    
    def get_dataframe(self) -> pd.DataFrame:
        return pd.DataFrame([a.to_dict() for a in self._activities])
    
    def export_to_excel(self, filepath: str = None):
        if not filepath:
            timestamp = pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')
            filepath = os.path.join(self.export_dir, f'market_scan_{timestamp}.xlsx')
        df = self.get_dataframe()
        df.to_excel(filepath, index=False)
        return filepath
    
    def export_to_csv(self, filepath: str = None):
        if not filepath:
            timestamp = pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')
            filepath = os.path.join(self.export_dir, f'market_scan_{timestamp}.csv')
        df = self.get_dataframe()
        df.to_csv(filepath, index=False, encoding='utf-8-sig')
        return filepath
    
    def clear_data(self):
        self._activities = []
        self._save_data()
    
    def update_activity(self, index: int, activity: MarketActivity):
        if 0 <= index < len(self._activities):
            self._activities[index] = activity
            self._save_data()
