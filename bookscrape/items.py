# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class BookItem(scrapy.Item):
    # define the fields for your item here like:
    # name = scrapy.Field()
    title = scrapy.Field()
    price = scrapy.Field()
    details_link = scrapy.Field()
    description = scrapy.Field()
    upc = scrapy.Field()
    availability = scrapy.Field()
    reviews_number = scrapy.Field()
