import json
import os
from abc import ABC, abstractmethod
import requests
from bs4 import BeautifulSoup
import pandas as pd
from typing import Dict, List, Any

class BaseCrawler(ABC):
    def __init__(self, product_type: str):
        self.base_url = "https://techcombank.com/khach-hang-ca-nhan"
        self.product_type = product_type
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
    def get_page_content(self, url: str) -> BeautifulSoup:
        """Get page content and return BeautifulSoup object"""
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return BeautifulSoup(response.text, 'lxml')
    
    def save_to_json(self, data: List[Dict[str, Any]], filename: str):
        """Save data to JSON file"""
        output_dir = "output"
        os.makedirs(output_dir, exist_ok=True)
        
        filepath = os.path.join(output_dir, f"{filename}.json")
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            
    def save_to_csv(self, data: List[Dict[str, Any]], filename: str):
        """Save data to CSV file"""
        output_dir = "output"
        os.makedirs(output_dir, exist_ok=True)
        
        df = pd.DataFrame(data)
        filepath = os.path.join(output_dir, f"{filename}.csv")
        df.to_csv(filepath, index=False, encoding='utf-8')
    
    @abstractmethod
    def crawl(self):
        """Main crawling method to be implemented by child classes"""
        pass
    
    def process_product(self, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """Process and format product data according to schema"""
        return {
            'title': product_data.get('title', ''),
            'description': product_data.get('description', ''),
            'user_portrait': product_data.get('user_portrait'),
            'type': self.product_type,
            'metadata': {
                k: v for k, v in product_data.items() 
                if k not in ['title', 'description', 'user_portrait', 'type']
            }
        } 