AUTHOR = 'Felix Salfner'
SITENAME = 'iButtonCycle App'
SITEURL = 'http://127.0.0.1:8000'

PATH = 'content'
STATIC_PATHS = ['images', 'download', '.well-known']

TIMEZONE = 'Europe/Berlin'

DEFAULT_LANG = 'de'


# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

AUTHOR_SAVE_AS = ''

PLUGINS = None

JINJA_GLOBALS = {
    "SITEURL" : SITEURL,  
}

# Blogroll
LINKS = (('Pelican', 'https://getpelican.com/'),
         ('Python.org', 'https://www.python.org/'),
         ('Jinja2', 'https://palletsprojects.com/p/jinja/'),
         ('You can modify those links in your config file', '#'),)

# Social widget
SOCIAL = (('You can add links in your config file', '#'),
          ('Another social link', '#'),)

DEFAULT_PAGINATION = 10

# Uncomment following line if you want document-relative URLs when developing
#RELATIVE_URLS = True