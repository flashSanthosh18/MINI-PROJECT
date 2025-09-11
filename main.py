#!/usr/bin/env python3
"""
IMDb Movie Scraper - Main Entry Point
Scrapes 2024 movie data from IMDb using Selenium
"""

import sys
import logging
from scraper.imdb_scraper import IMDbScraper
from scraper.alternative_scraper import AlternativeIMDbScraper
from scraper.config import ScrapingConfig
from utils.data_processor import DataProcessor

def setup_logging():
    """Configure logging for the application"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('imdb_scraper.log'),
            logging.StreamHandler(sys.stdout)
        ]
    )

def main():
    """Main function to run the IMDb scraper"""
    setup_logging()
    logger = logging.getLogger(__name__)
    
    scraper = None
    try:
        logger.info("Starting IMDb Movie Scraper for 2024 movies")
        
        # Initialize configuration
        config = ScrapingConfig()
        
        # Try Selenium scraper first, fallback to alternative scraper
        try:
            logger.info("Attempting to use Selenium scraper...")
            scraper = IMDbScraper(config)
            logger.info("Selenium scraper initialized successfully")
        except Exception as selenium_error:
            logger.warning(f"Selenium scraper failed to initialize: {str(selenium_error)}")
            logger.info("Falling back to alternative scraper...")
            scraper = AlternativeIMDbScraper(config)
            logger.info("Alternative scraper initialized successfully")
        
        # Scrape movie data
        logger.info("Beginning scraping process...")
        movies_data = scraper.scrape_2024_movies()
        
        if not movies_data:
            logger.warning("No movie data was scraped")
            return
        
        logger.info(f"Successfully scraped {len(movies_data)} movies")
        
        # Process and export data
        processor = DataProcessor()
        output_file = processor.export_to_csv(movies_data, 'imdb_2024_movies.csv')
        
        logger.info(f"Movie data exported to: {output_file}")
        logger.info("Scraping completed successfully!")
        
    except KeyboardInterrupt:
        logger.info("Scraping interrupted by user")
    except Exception as e:
        logger.error(f"An error occurred: {str(e)}")
        sys.exit(1)
    finally:
        # Cleanup
        if scraper is not None and hasattr(scraper, 'close'):
            scraper.close()

if __name__ == "__main__":
    main()
