from collectors.sources import SOURCES
from collectors.rss_parser import parse_rss
from database.storage import load_data, save_data
from collectors.latam_filter import LATAM_KEYWORDS


def is_latam_related(item):
    text = (item["title"] + " " + item["summary"]).lower()
    return any(k in text for k in LATAM_KEYWORDS)


def run_collector():
    existing = load_data()
    existing_titles = {item.get("title") for item in existing if "title" in item}

    collected_items = []

    for source in SOURCES:
        print(f"Taranıyor: {source['name']} ...")
        items = parse_rss(source)

        for item in items:
            if item["title"] not in existing_titles:

                # --- LATAM FİLTRESİ
                if not is_latam_related(item):
                    continue  # LATAM dışı haber → atla

                collected_items.append(item)
                existing_titles.add(item["title"])

    if collected_items:
        print(f"{len(collected_items)} yeni LATAM haberi bulundu.")
        existing.extend(collected_items)
        save_data(existing)
    else:
        print("Yeni LATAM haberi bulunamadı.")


if __name__ == "__main__":
    run_collector()
