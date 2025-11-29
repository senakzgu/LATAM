import feedparser
from datetime import datetime

def parse_rss(source):
    """
    Tek bir RSS kaynağını okur ve normalize edilmiş haber listesi döner.

    source = { "name": "...", "url": "..." }
    """

    url = source["url"]
    name = source["name"]

    feed = feedparser.parse(url)

    items = []

    for entry in feed.entries:
        # Yayın tarihini normalize ediyoruz
        pub_date = None
        if hasattr(entry, "published_parsed") and entry.published_parsed:
            pub_date = datetime(*entry.published_parsed[:6]).isoformat()

        # Her haberi standart bir formata dönüştürüyoruz
        normalized = {
            "title": entry.title if hasattr(entry, "title") else None,
            "link": entry.link if hasattr(entry, "link") else None,
            "summary": entry.summary if hasattr(entry, "summary") else "",
            "published": pub_date,
            "source": name
        }

        items.append(normalized)

    return items
