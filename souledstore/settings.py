# Scrapy settings for souledstore project
#
# For simplicity, this file contains only settings considered important or
# commonly used. You can find more settings consulting the documentation:
#
#     https://docs.scrapy.org/en/latest/topics/settings.html
#     https://docs.scrapy.org/en/latest/topics/downloader-middleware.html
#     https://docs.scrapy.org/en/latest/topics/spider-middleware.html

BOT_NAME = "souledstore"

SPIDER_MODULES = ["souledstore.spiders"]
NEWSPIDER_MODULE = "souledstore.spiders"

ADDONS = {}


# Crawl responsibly by identifying yourself (and your website) on the user-agent
#USER_AGENT = "souledstore (+http://www.yourdomain.com)"

# Obey robots.txt rules
ROBOTSTXT_OBEY = False

# Concurrency and throttling settings
#CONCURRENT_REQUESTS = 16
CONCURRENT_REQUESTS_PER_DOMAIN = 1
DOWNLOAD_DELAY = 1

# Disable cookies (enabled by default)
#COOKIES_ENABLED = False

# Disable Telnet Console (enabled by default)
#TELNETCONSOLE_ENABLED = False

# Override the default request headers:
DEFAULT_REQUEST_HEADERS =  {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9',
    'device-memory': '16',
    'downlink': '10',
    'dpr': '1.5',
    'ect': '4g',
    'priority': 'u=0, i',
    'rtt': '50',
    'sec-ch-device-memory': '16',
    'sec-ch-dpr': '1.5',
    'sec-ch-ua': '"Chromium";v="148", "Google Chrome";v="148", "Not/A)Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-ch-viewport-height': '258',
    'sec-ch-viewport-width': '1280',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'none',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
    'viewport-width': '1280',
    # 'cookie': '_scid=UPoT6P-_Pg_j5wa2wB278EkP325E5amG; source=google; source=google; unbxd.userId=uid-1779340683426-41086; _clck=cpbso0%5E2%5Eg68%5E0%5E2332; _gid=GA1.2.1001054330.1779340684; _gac_UA-40900109-1=1.1779340684.CjwKCAjwt7XQBhBkEiwAtStpp_GgKgdVa3Tu8r6pAwh8iai6Q2Sav9pn4F3qw3x3-gLdtiEago4EexoCUNEQAvD_BwE; _gcl_aw=GCL.1779340684.CjwKCAjwt7XQBhBkEiwAtStpp_GgKgdVa3Tu8r6pAwh8iai6Q2Sav9pn4F3qw3x3-gLdtiEago4EexoCUNEQAvD_BwE; _gcl_gs=2.1.k1$i1779340682$u18934013; _gcl_au=1.1.1606427492.1779340684; _sctr=1%7C1779301800000; __stgeo=IjAi; __stbpnenable=MQ%3D%3D; __stdf=MA%3D%3D; _fbp=fb.1.1779340689963.795154904980866694; __tr_jr=W3sidXRtcyI6Imdvb2dsZSIsInRzIjoiMjAyNi0wNS0yMVQwNToxODowMi45NzhaIiwidXRtYyI6IlRTU19TZWFyY2hfQnJhbmRlZF9Db3JlX1JldmFtcGVkX1JNIiwidXRtZCI6ImNwYyIsImVuYyI6InllcyJ9LHsidXRtcyI6Im9yZ2FuaWMiLCJ0cyI6IjIwMjYtMDUtMjFUMDU6MjA6NTYuNDIyWiIsImVuYyI6InllcyJ9XQ==; _uetsid=75624a8054d411f182565149c51c2dea; _uetvid=7562991054d411f196b00f59afa1f39c; __tr_luptv=1779343928983; _scid_r=anoT6P-_Pg_j5wa2wB278EkP325E5amGiwXIMA; unbxd.visit=repeat; unbxd.visitId=visitId-1779343930610-40491; _ga_4W6E0TYD2Y=GS2.1.s1779343931$o2$g1$t1779343933$j58$l0$h0; __stp=eyJ2aXNpdCI6InJldHVybmluZyIsInV1aWQiOiIzZDg5NTM2NS0yYzYxLTQ1NzQtODlmMy05NDA2NDNhMTFjNDQifQ%3D%3D; __sts=eyJzaWQiOjE3NzkzNDM5MzM1MjQsInR4IjoxNzc5MzQzOTMzNTI0LCJ1cmwiOiJodHRwcyUzQSUyRiUyRnd3dy50aGVzb3VsZWRzdG9yZS5jb20lMkZ3b21lbiIsInBldCI6MTc3OTM0MzkzMzUyNCwic2V0IjoxNzc5MzQzOTMzNTI0fQ%3D%3D; _clsk=13dtgph%5E1779343938996%5E2%5E1%5Ex.clarity.ms%2Fcollect; _gat_gtag_UA_40900109_1=1; _ga=GA1.1.233485920.1779340684; _ga_NXPBDLCSFK=GS2.1.s1779343939$o2$g1$t1779343940$j59$l0$h0; dicbo_id=%7B%22dicbo_fetch%22%3A1779343940178%7D',
}

# Enable or disable spider middlewares
# See https://docs.scrapy.org/en/latest/topics/spider-middleware.html
#SPIDER_MIDDLEWARES = {
#    "souledstore.middlewares.SouledstoreSpiderMiddleware": 543,
#}

# Enable or disable downloader middlewares
# See https://docs.scrapy.org/en/latest/topics/downloader-middleware.html
#DOWNLOADER_MIDDLEWARES = {
#    "souledstore.middlewares.SouledstoreDownloaderMiddleware": 543,
#}

# Enable or disable extensions
# See https://docs.scrapy.org/en/latest/topics/extensions.html
#EXTENSIONS = {
#    "scrapy.extensions.telnet.TelnetConsole": None,
#}

# Configure item pipelines
# See https://docs.scrapy.org/en/latest/topics/item-pipeline.html
ITEM_PIPELINES = {
   "souledstore.pipelines.SouledstorePipeline": 300,
}

# Enable and configure the AutoThrottle extension (disabled by default)
# See https://docs.scrapy.org/en/latest/topics/autothrottle.html
#AUTOTHROTTLE_ENABLED = True
# The initial download delay
#AUTOTHROTTLE_START_DELAY = 5
# The maximum download delay to be set in case of high latencies
#AUTOTHROTTLE_MAX_DELAY = 60
# The average number of requests Scrapy should be sending in parallel to
# each remote server
#AUTOTHROTTLE_TARGET_CONCURRENCY = 1.0
# Enable showing throttling stats for every response received:
#AUTOTHROTTLE_DEBUG = False

# Enable and configure HTTP caching (disabled by default)
# See https://docs.scrapy.org/en/latest/topics/downloader-middleware.html#httpcache-middleware-settings
#HTTPCACHE_ENABLED = True
#HTTPCACHE_EXPIRATION_SECS = 0
#HTTPCACHE_DIR = "httpcache"
#HTTPCACHE_IGNORE_HTTP_CODES = []
#HTTPCACHE_STORAGE = "scrapy.extensions.httpcache.FilesystemCacheStorage"

# Set settings whose default value is deprecated to a future-proof value
FEED_EXPORT_ENCODING = "utf-8"
