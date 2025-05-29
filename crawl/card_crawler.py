from .base_crawler import BaseCrawler
from bs4 import BeautifulSoup
from typing import Dict, List, Any
import logging
import json

logger = logging.getLogger(__name__)

class CardCrawler(BaseCrawler):
    def __init__(self):
        super().__init__("CARD")
        self.base_urls = [
            "https://techcombank.com/khach-hang-ca-nhan/chi-tieu/the/the-tin-dung",
            "https://techcombank.com/khach-hang-ca-nhan/chi-tieu/the/the-thanh-toan"
        ]
        
    def crawl(self):
        """Crawl card products from Techcombank"""
        # Step 1: Get all card links from both credit and debit card pages
        card_links = []
        for url in self.base_urls:
            links = self._get_card_links(url)
            card_links.extend(links)
            
        logger.info(f"Found {len(card_links)} card links")
        
        # Step 2: Visit each card's detail page
        products = []
        for link in card_links:
            try:
                product_data = self._extract_card_detail(link)
                if product_data:
                    products.append(self.process_product(product_data))
            except Exception as e:
                logger.error(f"Error processing card at {link}: {str(e)}")
        
        # Save results
        self.save_to_json(products, 'cards')
        self.save_to_csv(products, 'cards')
        
    def _get_card_links(self, url: str) -> List[str]:
        """Get all card links from the card listing page"""
        soup = self.get_page_content(url)
        print(soup)
        card_links = []
        
        # Find all card items
        card_items = soup.find_all('div', class_='list-card-product__grid-item')
        
        for item in card_items:
            try:
                # Get the card type from data-type attribute
                card_type = item.get('data-type', '')
                
                # Find the "Tìm hiểu thêm" link
                detail_link = item.find('a', class_='cta-button--link')
                if detail_link and detail_link.get('href'):
                    href = detail_link['href']
                    if href.startswith('/'):
                        href = f"https://techcombank.com{href}"
                    card_links.append(href)
                    
                    # Log the found card
                    card_name = item.find('h3').text.strip() if item.find('h3') else 'Unknown'
                    logger.info(f"Found card: {card_name} - {href}")
                    
            except Exception as e:
                logger.error(f"Error extracting card link: {str(e)}")
                
        return card_links
        
    def _extract_card_detail(self, url: str) -> Dict[str, Any]:
        """Extract data from a card's detail page"""
        soup = self.get_page_content(url)
        
        try:
            # Extract basic information
            title = soup.find('h1').text.strip()
            description = soup.find('div', class_='product-description').text.strip()
            
            # Extract features and benefits
            features = []
            benefits = []
            feature_section = soup.find('div', class_='features-section')
            if feature_section:
                features = [li.text.strip() for li in feature_section.find_all('li')]
            
            benefit_section = soup.find('div', class_='benefits-section')
            if benefit_section:
                benefits = [li.text.strip() for li in benefit_section.find_all('li')]
            
            # Extract fees
            fees = self._extract_fees(soup)
            
            # Extract requirements
            requirements = []
            req_section = soup.find('div', class_='requirements-section')
            if req_section:
                requirements = [li.text.strip() for li in req_section.find_all('li')]
            
            # Extract FAQ
            faqs = []
            faq_section = soup.find('div', class_='faq-section')
            if faq_section:
                for qa in faq_section.find_all('div', class_='faq-item'):
                    question = qa.find('div', class_='question').text.strip()
                    answer = qa.find('div', class_='answer').text.strip()
                    faqs.append({'question': question, 'answer': answer})
            
            # Extract card type and category
            card_type = 'CREDIT' if 'the-tin-dung' in url else 'DEBIT'
            card_category = self._extract_card_category(soup)
            
            # Extract additional metadata
            metadata = {
                'features': features,
                'benefits': benefits,
                'requirements': requirements,
                'fees': fees,
                'faqs': faqs,
                'card_type': card_type,
                'card_category': card_category,
                'url': url
            }
            
            return {
                'title': title,
                'description': description,
                'metadata': metadata
            }
            
        except Exception as e:
            logger.error(f"Error extracting card detail from {url}: {str(e)}")
            return None
            
    def _extract_fees(self, soup: BeautifulSoup) -> Dict[str, str]:
        """Extract fee information from card detail page"""
        fees = {}
        fee_section = soup.find('div', class_='fees-section')
        if fee_section:
            for fee_item in fee_section.find_all('div', class_='fee-item'):
                fee_name = fee_item.find('div', class_='fee-name').text.strip()
                fee_value = fee_item.find('div', class_='fee-value').text.strip()
                fees[fee_name] = fee_value
        return fees
        
    def _extract_card_category(self, soup: BeautifulSoup) -> str:
        """Extract card category from the page"""
        category = ''
        category_section = soup.find('div', class_='card-category')
        if category_section:
            category = category_section.text.strip()
        return category 