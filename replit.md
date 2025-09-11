# IMDb Movie Scraper

## Overview

This project is a Python-based web scraper that extracts 2024 movie data from IMDb using Selenium WebDriver. The application scrapes movie information including titles, ratings, genres, directors, and cast information from IMDb's search results pages, then processes and exports the data to CSV format for analysis.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Core Architecture Pattern
The application follows a modular, object-oriented design with clear separation of concerns:

- **Scraper Module**: Contains the main scraping logic and configuration
- **Utils Module**: Handles data processing and export functionality
- **Main Entry Point**: Orchestrates the scraping workflow

### Web Scraping Framework
- **Technology**: Selenium WebDriver with Chrome browser
- **Approach**: Automated browser-based scraping for JavaScript-heavy pages
- **Configuration**: Headless browser mode with configurable user agents and timeouts
- **Rationale**: IMDb requires JavaScript execution, making Selenium more suitable than static scrapers

### Data Processing Pipeline
- **Extraction**: Selenium-based data extraction from IMDb search pages
- **Cleaning**: Data validation and normalization in DataProcessor
- **Export**: CSV output using pandas for structured data storage
- **Logging**: Comprehensive logging for monitoring and debugging

### Error Handling and Resilience
- **Retry Logic**: Configurable retry attempts for failed requests
- **Timeout Management**: Element wait timeouts and page load delays
- **Exception Handling**: Specific handling for Selenium-related exceptions
- **Rate Limiting**: Built-in delays between requests to respect site limits

### Configuration Management
- **Centralized Config**: ScrapingConfig dataclass for all scraping parameters
- **Flexible Limits**: Configurable maximum pages, movies, and retry settings
- **Browser Options**: Customizable Chrome options for different environments

## External Dependencies

### Web Scraping Framework
- **Selenium WebDriver**: Browser automation for JavaScript-heavy pages
- **ChromeDriver**: Chrome browser automation driver

### Data Processing Libraries
- **pandas**: Data manipulation and CSV export functionality
- **Python csv module**: Alternative CSV processing capability

### Target Website
- **IMDb (imdb.com)**: Primary data source for movie information
- **Specific Endpoints**: 2024 movie search results pages with filtering

### Development Tools
- **Python logging**: Built-in logging for application monitoring
- **dataclasses**: Configuration object definition
- **typing**: Type hints for better code documentation

### Browser Requirements
- **Google Chrome**: Required browser for Selenium automation
- **Chrome WebDriver**: Browser driver for programmatic control