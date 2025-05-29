from .base_crawler import BaseCrawler
from bs4 import BeautifulSoup
from typing import Dict, List, Any

class LoanCrawler(BaseCrawler):
    def __init__(self):
        super().__init__("LOAN")
        
    def crawl(self):
        """Crawl loan products from Techcombank"""
        soup = self.get_page_content(self.base_url)
        products = []
        
        # Find all loan products
        loan_sections = soup.find_all('div', class_='loan-product')
        
        for loan in loan_sections:
            product_data = self._extract_loan_data(loan)
            if product_data:
                products.append(self.process_product(product_data))
        
        # Save results
        self.save_to_json(products, 'loans')
        self.save_to_csv(products, 'loans')
        
    def _extract_loan_data(self, loan_element: BeautifulSoup) -> Dict[str, Any]:
        """Extract data from a loan product element"""
        try:
            title = loan_element.find('h3').text.strip()
            description = loan_element.find('p', class_='description').text.strip()
            
            # Extract additional metadata
            metadata = {
                'loan_type': loan_element.get('data-loan-type', ''),
                'interest_rate': self._extract_interest_rate(loan_element),
                'loan_amount': self._extract_loan_amount(loan_element),
                'loan_term': self._extract_loan_term(loan_element),
                'requirements': [li.text.strip() for li in loan_element.find_all('li', class_='requirement')],
                'documents': [li.text.strip() for li in loan_element.find_all('li', class_='document')],
                'features': [li.text.strip() for li in loan_element.find_all('li', class_='feature')]
            }
            
            return {
                'title': title,
                'description': description,
                'metadata': metadata
            }
        except Exception as e:
            print(f"Error extracting loan data: {str(e)}")
            return None
            
    def _extract_interest_rate(self, loan_element: BeautifulSoup) -> Dict[str, str]:
        """Extract interest rate information"""
        rates = {}
        rate_section = loan_element.find('div', class_='interest-rates')
        if rate_section:
            for rate_item in rate_section.find_all('div', class_='rate-item'):
                rate_type = rate_item.find('span', class_='rate-type').text.strip()
                rate_value = rate_item.find('span', class_='rate-value').text.strip()
                rates[rate_type] = rate_value
        return rates
        
    def _extract_loan_amount(self, loan_element: BeautifulSoup) -> Dict[str, str]:
        """Extract loan amount information"""
        amounts = {}
        amount_section = loan_element.find('div', class_='loan-amount')
        if amount_section:
            min_amount = amount_section.find('span', class_='min-amount').text.strip()
            max_amount = amount_section.find('span', class_='max-amount').text.strip()
            amounts['min'] = min_amount
            amounts['max'] = max_amount
        return amounts
        
    def _extract_loan_term(self, loan_element: BeautifulSoup) -> Dict[str, str]:
        """Extract loan term information"""
        terms = {}
        term_section = loan_element.find('div', class_='loan-term')
        if term_section:
            min_term = term_section.find('span', class_='min-term').text.strip()
            max_term = term_section.find('span', class_='max-term').text.strip()
            terms['min'] = min_term
            terms['max'] = max_term
        return terms 