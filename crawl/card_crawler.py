from .base_crawler import BaseCrawler
from bs4 import BeautifulSoup
from typing import Dict, List, Any

class CardCrawler(BaseCrawler):
    def __init__(self):
        super().__init__("CARD")
        
    def crawl(self):
        """Crawl card products from Techcombank"""
        soup = self.get_page_content(self.base_url)
        products = []
        
        # Find all card products
        card_sections = soup.find_all('div', class_='card-product')
        
        for card in card_sections:
            product_data = self._extract_card_data(card)
            if product_data:
                products.append(self.process_product(product_data))
        
        # Save results
        self.save_to_json(products, 'cards')
        self.save_to_csv(products, 'cards')
        
    def _extract_card_data(self, card_element: BeautifulSoup) -> Dict[str, Any]:
        """Extract data from a card product element"""
        try:
            title = card_element.find('h3').text.strip()
            description = card_element.find('p', class_='description').text.strip()
            
            # Extract additional metadata
            metadata = {
                'features': [li.text.strip() for li in card_element.find_all('li', class_='feature')],
                'benefits': [li.text.strip() for li in card_element.find_all('li', class_='benefit')],
                'requirements': [li.text.strip() for li in card_element.find_all('li', class_='requirement')],
                'fees': self._extract_fees(card_element),
                'card_type': card_element.get('data-card-type', ''),
                'card_category': card_element.get('data-category', '')
            }
            
            return {
                'title': title,
                'description': description,
                'metadata': metadata
            }
        except Exception as e:
            print(f"Error extracting card data: {str(e)}")
            return None
            
    def _extract_fees(self, card_element: BeautifulSoup) -> Dict[str, str]:
        """Extract fee information from card element"""
        fees = {}
        fee_section = card_element.find('div', class_='fees')
        if fee_section:
            for fee_item in fee_section.find_all('div', class_='fee-item'):
                fee_name = fee_item.find('span', class_='fee-name').text.strip()
                fee_value = fee_item.find('span', class_='fee-value').text.strip()
                fees[fee_name] = fee_value
        return fees 