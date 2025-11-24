import scrapy
from zara_scraper.items import ZaraItem
from scrapy_playwright.page import PageMethod

class ZaraSpider(scrapy.Spider):
    name = "zara"
    
    def start_requests(self):
        url = "https://www.zara.com/es/en/woman-new-in-l1180.html?v1=2417686" # Default to Woman New In
        yield scrapy.Request(
            url,
            meta={
                "playwright": True,
                "playwright_include_page": True,
                "playwright_page_methods": [
                    PageMethod("wait_for_selector", "ul.product-grid__product-list"),
                    # Scroll down to trigger lazy loading
                    PageMethod("evaluate", "window.scrollBy(0, document.body.scrollHeight)"),
                    PageMethod("wait_for_timeout", 5000), # Wait for images to load
                    PageMethod("evaluate", "window.scrollBy(0, document.body.scrollHeight)"),
                    PageMethod("wait_for_timeout", 5000),
                ],
            },
        )

    async def parse(self, response):
        page = response.meta["playwright_page"]
        
        # Debug: Take screenshot
        await page.screenshot(path="debug_zara.png", full_page=True)
        
        # Debug: Log title
        title = await page.title()
        self.logger.info(f"Page Title: {title}")

        # Use Playwright to query elements directly to be sure
        # Sometimes Scrapy response body isn't fully updated with shadow DOM or complex hydration
        # But for now let's stick to response.css if possible, or use page.content()
        
        content = await page.content()
        from scrapy.http import HtmlResponse
        response = HtmlResponse(url=response.url, body=content, encoding='utf-8')

        products = response.css("li.product-grid-product")
        self.logger.info(f"Found {len(products)} products")
        
        for product in products:
            item = ZaraItem()
            
            # Extract Image URL
            # Try to find the main image
            image_url = product.css("img.media-image__image::attr(src)").get()
            if not image_url:
                # Try srcset and get the last one (usually highest res)
                srcset = product.css("img.media-image__image::attr(srcset)").get()
                if srcset:
                    image_url = srcset.split(",")[-1].split(" ")[0]
            
            if image_url:
                item['image_urls'] = [image_url]
                item['product_name'] = product.css("a.product-link::text").get()
                yield item
        
        await page.close()
