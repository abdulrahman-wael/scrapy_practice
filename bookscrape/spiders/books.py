import os
import scrapy
from scrapy.loader import ItemLoader # it's best practice to use ItemLoader but in the real world this might be different
from scrapy.crawler import CrawlerProcess
from ..items import BookItem

class BooksSpider(scrapy.Spider):
    name = 'book_loader'
    start_urls = ['']
    try:
        os.remove('results.csv')
    except OSError:
        pass

    def __init__(self):
        self.description = ''
        self.upc = ''
        self.availability = ''
        self.reviews_number = ''
        counter = 2
    
    def start_requests(self):
        yield scrapy.Request('https://books.toscrape.com/', callback=self.parse)

    def parse(self, response):
        all_books = response.xpath('//li[@class="col-xs-6 col-sm-4 col-md-3 col-lg-3"]') # the period before the path is for limitting the results not to be too large

        for book in all_books:
            # get details link
            details_link = book.xpath('//a/@href').get()

            yield response.follow(url=details_link, callback=self.parse_detail)

            loader = ItemLoader(item=BookItem(), selector= book, response=response)
            loader.add_xpath("title", './/a/@title')
            loader.add_xpath("price", './/p[@class="price_color"]/text()')
            loader.add_xpath("details_link", './/a/@href')
            loader.add_xpath("description", self.description)
            loader.add_xpath("upc", self.upc)
            loader.add_xpath("availability", self.availability)
            loader.add_xpath("reviews_number", self.reviews_number)

            yield loader.load_item()

        # go to the next page
        next_page  = response.xpath('//li[@class="next"]/a/@href')
        counter -=1
        if next_page and counter > 0:
            yield response.follow(url=next_page, callback=self.parse)


    def parse_detail(self, response):
        # set variables of the details pages
        self.description = response.xpath('//article[@class="product_page"]/p/text()').get() # no need for the dot
        self.upc = response.xpath('.//tr[position() = 1]/td/text()')
        self.availability = response.xpath('.//tr[position() = 6]/td/text()')
        self.reviews_number = response.xpath('.//tr[position() = 7]/td/text()')



if __name__ == '__main__':
    # create instance called 'CL'
    cl = CrawlerProcess(
        settings={
            'FEEDS': {
                'results.csv':{'format':'csv'}
            } # we've used to do: feeds_format, feeds_uri ... but this is the new way
        }
    ) # new way for outputting data 

    cl.crawl(BooksSpider)
    cl.start()