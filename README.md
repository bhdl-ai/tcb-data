# TCB Data - Techcombank Card Information Crawler

A Python-based web crawler and data extraction tool for Techcombank (Vietnam) credit and debit card information. This project automatically scrapes card details, features, fees, and promotional offers from Techcombank's official website.

## 🎯 Features

- **Automated Card Data Extraction**: Crawls both credit and debit card information from Techcombank's GraphQL API
- **Data Cleaning**: Converts HTML content to clean, readable text format
- **CSV Export**: Outputs structured data in CSV format for analysis
- **Database Schema**: Includes SQL schema for data storage and analysis
- **Comprehensive Coverage**: Extracts card features, fees, offers, application conditions, and more

## 📁 Project Structure

```
tcb-data/
├── crawl/                          # Web crawler modules
│   ├── card_crawler.py             # Main crawler implementation
│   ├── __init__.py                 # Package initialization
│   └── example_res/                # Example response data
├── output/                         # Generated data files
│   ├── cards.csv                   # Extracted card information
│   └── user_feature_snapshot.csv   # Customer feature data
├── dummy/                          # Test/sample data
├── env/                           # Virtual environment
├── run_crawler.py                  # Main execution script
├── create_table.sql               # Database schema definitions
├── requirements.txt               # Python dependencies
└── README.md                      # Project documentation
```

## 🚀 Quick Start

### Prerequisites

- Python 3.7+
- pip package manager

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd tcb-data
```

2. Create and activate virtual environment:
```bash
python -m venv env
source env/bin/activate  # On Windows: env\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### Usage

Run the crawler to extract latest card data:

```bash
python run_crawler.py
```

This will:
- Connect to Techcombank's GraphQL API
- Extract credit and debit card information
- Clean and structure the data
- Save results to `output/cards.csv`

## 📊 Data Schema

### Cards Data (cards.csv)

| Field | Description |
|-------|-------------|
| `category` | Card category (Credit Card/Debit Card) |
| `card_id` | Unique card identifier |
| `card_title` | Full card name |
| `card_type` | Card type classifications |
| `notes` | Key features and benefits |
| `card_image` | URL to card image |
| `detail_link` | Link to detailed card information |
| `outstanding_offers` | Current promotional offers |
| `application_conditions` | Eligibility requirements |
| `fee_interest` | Fee structure and interest rates |
| `compare_text` | Comparison highlights |
| `card_offers` | Special offers and rewards |
| `utilities` | Additional utilities and features |
| `register_now_label` | Registration call-to-action text |
| `apply_now_label` | Application call-to-action text |

### Database Schema

The project includes SQL schemas for:
- **user_feature_snapshot**: Customer demographic and behavioral data
- **customers**: Customer profiles and engagement metrics

## 🛠️ Technical Details

### Data Sources

- **Primary API**: Techcombank GraphQL endpoint
- **Data Format**: JSON responses converted to structured CSV
- **Update Frequency**: On-demand via manual execution

### Data Processing

1. **API Query**: Uses GraphQL to fetch card data
2. **HTML Cleaning**: BeautifulSoup removes HTML tags and formats lists
3. **Data Transformation**: Converts nested JSON to flat CSV structure
4. **Output Generation**: Saves to CSV with UTF-8 encoding

### Key Components

- **CardCrawler**: Main crawler class handling API interactions
- **HTML Cleaning**: Converts HTML content to readable text
- **Data Parsing**: Extracts and structures relevant card information
- **CSV Export**: Formats and saves data for analysis

## 📋 Dependencies

- `requests==2.31.0` - HTTP library for API calls
- `pandas==2.1.4` - Data manipulation and CSV handling
- `beautifulsoup4==4.12.2` - HTML parsing and cleaning

## 🔧 Configuration

The crawler is pre-configured with:
- Techcombank GraphQL endpoint
- Required headers for API access
- Card category paths for credit and debit cards
- Output directory structure

## 📈 Use Cases

- **Market Research**: Analyze Techcombank's card offerings
- **Competitive Analysis**: Compare card features and benefits
- **Data Analysis**: Process card information for insights
- **Application Development**: Integrate card data into applications
- **Academic Research**: Study banking product structures

## ⚠️ Legal Notice

This tool is for educational and research purposes. Please ensure compliance with:
- Techcombank's terms of service
- Applicable data protection regulations
- Responsible web scraping practices

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📧 Support

For questions or issues, please open an issue in the repository.

---

**Note**: This project is not affiliated with Techcombank. All card information belongs to Techcombank and is used for informational purposes only.