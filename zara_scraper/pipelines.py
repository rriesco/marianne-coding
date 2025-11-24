import scrapy
from scrapy.pipelines.images import ImagesPipeline
from scrapy.exceptions import DropItem
import os
import requests
from urllib.parse import urlparse

class ImageDownloadPipeline:
    def process_item(self, item, spider):
        if 'image_urls' in item:
            for image_url in item['image_urls']:
                self.download_image(image_url, spider)
        return item

    def download_image(self, url, spider):
        try:
            response = requests.get(url, stream=True)
            if response.status_code == 200:
                # Extract filename from URL
                parsed_url = urlparse(url)
                filename = os.path.basename(parsed_url.path)
                if not filename:
                    filename = f"image_{hash(url)}.jpg"
                
                # Ensure unique filename
                filepath = os.path.join(spider.settings.get('IMAGES_STORE'), filename)
                
                with open(filepath, 'wb') as f:
                    for chunk in response.iter_content(1024):
                        f.write(chunk)
                spider.logger.info(f"Downloaded image: {filepath}")
            else:
                spider.logger.warning(f"Failed to download image: {url} (Status: {response.status_code})")
        except Exception as e:
            spider.logger.error(f"Error downloading image {url}: {e}")
