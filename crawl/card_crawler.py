import requests
import json
import pandas as pd
from typing import List, Dict
import os
import re
from bs4 import BeautifulSoup

class CardCrawler:
	def __init__(self):
		self.url = "https://techcombank.com/content/_cq_graphql/techcombank/endpoint.json"
		self.headers = {
			'accept': '*/*',
			'accept-language': 'vi-VN,vi;q=0.9,en-GB;q=0.8,en;q=0.7,fr-FR;q=0.6,fr;q=0.5,en-US;q=0.4',
			'content-type': 'application/json; charset=UTF-8',
			'origin': 'https://techcombank.com',
			'referer': 'https://techcombank.com/khach-hang-ca-nhan/chi-tieu/the/the-tin-dung',
			'user-agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36',
			'x-requested-with': 'XMLHttpRequest'
		}
		
		self.query = """
		query getCreditDebitCardList($cardType: StringArrayFilter, $cardId: IntFilter, $cfPath: ID, $logOp: LogOp) {
			credit_debitCardDetailContentFragmentList(
				filter: {cardType: $cardType, _path: {_expressions: [{value: $cfPath, _operator: STARTS_WITH}]}, _logOp: $logOp, cardId: $cardId}
				sort: "cardId ASC"
			) {
				items {
					cardId
					cardType
					cardNudgeType
					displaySpecialOffer
					cardImage {
						... on ImageRef {
							_publishUrl
							_path
						}
					}
					cardBackgroundColor
					addToCompareLabel
					addedLabelText
					icon {
						... on ImageRef {
							_publishUrl
						}
						... on DocumentRef {
							_publishUrl
						}
					}
					iconAtlText
					cardTitle
					notesText
					findoutLabelText
					findoutMoreInternalLink {
						... on PageRef {
							_publishUrl
						}
					}
					findoutMoreExternalLink
					findoutMoreTarget
					findoutMoreNoFollow
					compareTextDetailsFor {
						html
					}
					outStandingOffers {
						html
					}
					utilities {
						html
					}
					appilicationConditions {
						html
					}
					feeInterest {
						html
					}
					cardOffers {
						html
					}
					learnMoreLabelText
					learnMoreInternalLink {
						... on PageRef {
							_publishUrl
						}
					}
					learnMoreExternalLink
					learnMoreTarget
					learnMoreNoFollow
					registerNowLabel
					registerNowCTA
					applynowLabelText
				}
			}
		}
		"""

	def clean_html_content(self, html_content: str) -> str:
		"""Clean HTML content by removing tags and converting lists to dashes"""
		if not html_content:
			return ""
			
		# Parse HTML
		soup = BeautifulSoup(html_content, 'html.parser')
		
		# Convert li elements to dashes
		for li in soup.find_all('li'):
			li.string = f"- {li.get_text().strip()}"
			
		# Get text and clean up
		text = soup.get_text()
		
		# Remove extra whitespace and newlines
		text = re.sub(r'\n\s*\n', '\n', text)
		text = text.strip()
		
		return text

	def fetch_cards(self, cf_path: str) -> List[Dict]:
		"""Fetch cards data for given cf_path"""
		variables = {
			"logOp": "OR",
			"cfPath": cf_path
		}
		
		payload = {
			"query": self.query,
			"variables": variables
		}
		
		response = requests.post(self.url, headers=self.headers, json=payload)
		if response.status_code == 200:
			data = response.json()
			if 'errors' in data:
				print(f"GraphQL Errors: {json.dumps(data['errors'], indent=2)}")
				return []
			return data.get('data', {}).get('credit_debitCardDetailContentFragmentList', {}).get('items', [])
		return []

	def parse_card_data(self, card: Dict, category: str) -> Dict:
		"""Parse important fields from card data"""
		return {
			'category': category,
			'card_id': card.get('cardId'),
			'card_title': card.get('cardTitle'),
			'card_type': ', '.join(card.get('cardType', [])),
			'notes': ', '.join(card.get('notesText', [])),
			'card_image': card.get('cardImage', {}).get('_publishUrl', ''),
			'detail_link': card.get('findoutMoreInternalLink', {}).get('_publishUrl', ''),
			'outstanding_offers': self.clean_html_content(card.get('outStandingOffers', {}).get('html', '')),
			'application_conditions': self.clean_html_content(card.get('appilicationConditions', {}).get('html', '')),
			'fee_interest': self.clean_html_content(card.get('feeInterest', {}).get('html', '')),
			'compare_text': self.clean_html_content(card.get('compareTextDetailsFor', {}).get('html', '')),
			'card_offers': self.clean_html_content(card.get('cardOffers', {}).get('html', '')),
			'utilities': self.clean_html_content(card.get('utilities', {}).get('html', '')),
			'register_now_label': card.get('registerNowLabel', ''),
			'apply_now_label': card.get('applynowLabelText', '')
		}

	def crawl_and_save(self):
		"""Crawl both credit and debit cards and save to CSV"""
		# Define card paths
		card_paths = {
			'Credit Card': '/content/dam/techcombank/master-data/cards/vi/credit-cards',
			'Debit Card': '/content/dam/techcombank/master-data/vi/cards/the-thanh-toan'
		}
		
		all_cards = []
		
		# Fetch and parse cards for each category
		for category, path in card_paths.items():
			cards = self.fetch_cards(path)
			parsed_cards = [self.parse_card_data(card, category) for card in cards]
			all_cards.extend(parsed_cards)
		
		# Convert to DataFrame and save to CSV
		df = pd.DataFrame(all_cards)
		
		# Create output directory if it doesn't exist
		os.makedirs('output', exist_ok=True)
		
		# Save to CSV
		output_path = 'output/cards.csv'
		df.to_csv(output_path, index=False, encoding='utf-8')
		print(f"Saved {len(all_cards)} cards to {output_path}")

if __name__ == "__main__":
	crawler = CardCrawler()
	crawler.crawl_and_save()

