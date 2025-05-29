from .card_crawler import CardCrawler
from .loan_crawler import LoanCrawler
import logging
import os

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    # Create output directory if it doesn't exist
    os.makedirs('output', exist_ok=True)
    
    # Initialize crawlers
    crawlers = [
        CardCrawler(),
        # LoanCrawler(),
        # Add other crawlers here as they are implemented
    ]
    
    # Run each crawler
    for crawler in crawlers:
        try:
            logger.info(f"Starting {crawler.product_type} crawler...")
            crawler.crawl()
            logger.info(f"Completed {crawler.product_type} crawler")
        except Exception as e:
            logger.error(f"Error in {crawler.product_type} crawler: {str(e)}")

if __name__ == "__main__":
    main() 