import os

BOT_NAME = "zara_scraper"

SPIDER_MODULES = ["zara_scraper.spiders"]
NEWSPIDER_MODULE = "zara_scraper.spiders"

# Obey robots.txt rules
ROBOTSTXT_OBEY = False

# Configure maximum concurrent requests performed by Scrapy (default: 16)
CONCURRENT_REQUESTS = 16

# Configure a delay for requests for the same website (default: 0)
DOWNLOAD_DELAY = 2

# Enable or disable cookies (enabled by default)
COOKIES_ENABLED = False

# Playwright Settings
DOWNLOAD_HANDLERS = {
    "http": "scrapy_playwright.handler.ScrapyPlaywrightDownloadHandler",
    "https": "scrapy_playwright.handler.ScrapyPlaywrightDownloadHandler",
}

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

PLAYWRIGHT_LAUNCH_OPTIONS = {
    "headless": True,
    "timeout": 30 * 1000,  # 30 seconds
    "args": [
        "--disable-blink-features=AutomationControlled",
        "--no-sandbox",
        "--disable-setuid-sandbox",
    ],
}

# Pipeline Settings
ITEM_PIPELINES = {
    "zara_scraper.pipelines.ImageDownloadPipeline": 1,
}

# Image Storage
IMAGES_STORE = os.path.join(os.getcwd(), "images")
