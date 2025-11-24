import scrapy

class ZaraItem(scrapy.Item):
    image_urls = scrapy.Field()
    images = scrapy.Field()
    product_name = scrapy.Field()
    category = scrapy.Field()
