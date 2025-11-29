import feedparser
from datetime import datetime

# Latin Amerika odaklı RSS kaynaklarını liste halinde tutuyoruz.
RSS_SOURCES = [
    "https://www.bleepingcomputer.com/feed/",
    "https://thehackernews.com/feeds/posts/default",
    "https://securelist.com/feed/",
    "https://www.welivesecurity.com/feed/"
]

def parse_rss(url):
    """Verilen RSS URL'sini okuyup normalize eder."""
    feed = feedparser.parse(url)

    items = []
    for entry in feed.entries:
        # Tarih formatı normalize ediliyor
        pub_date = None
        if hasattr(entry, "published"):
            try:
                pub_date = datetime(*entry.published_parsed[:6]).isoformat()
            except:
                pub_date = None

        items.append({
            "title": entry.title,
            "link": entry.link,
            "summary": entry.get("summary", ""),
            "published": pub_date,
            "source": url
        })

    return items


def collect_all_rss():
    """Liste içindeki tüm RSS kaynaklarını tarar."""
    all_items = []
    for src in RSS_SOURCES:
        try:
            parsed = parse_rss(src)
            all_items.extend(parsed)
        except Exception as e:
            print(f"Error reading {src}: {e}")
    return all_items
