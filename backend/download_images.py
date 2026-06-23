"""
download_images.py
-------------------
Downloads 3 images per historical place from Wikimedia Commons and saves
them into frontend/src/assets/images/<slug>/1.jpg, 2.jpg, 3.jpg

Run with:
    python download_images.py

Uses Wikimedia's public API (no API key needed) to search each category
page and pull direct image file URLs, then downloads them with requests.

NOTE: Wikimedia sometimes resets connections (WinError 10054) if requests
look automated or hit rate limits. We fix this with:
  - A requests.Session() with connection pooling + retry logic
  - A more realistic browser User-Agent
  - Short delays between requests
"""

import os
import time
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

CATEGORY_MAP = {
    "mohenjo-daro": "Mohenjo-daro",
    "taxila": "Taxila",
    "lahore-fort": "Lahore Fort",
    "badshahi-mosque": "Badshahi Mosque",
    "rohtas-fort": "Rohtas Fort",
    "harappa": "Harappa",
    "katas-raj-temples": "Katas Raj Temples",
    "minar-e-pakistan": "Minar-e-Pakistan",
    "kartarpur-gurdwara": "Gurdwara Darbar Sahib Kartarpur",
    "shalimar-gardens": "Shalimar Gardens (Lahore)",
}

OUTPUT_ROOT = os.path.join("..", "frontend", "src", "assets", "images")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 "
                  "PakistanHeritageExplorer/1.0 (portfolio project)"
}


def make_session():
    """
    Builds a requests.Session with automatic retries on connection errors
    and a backoff delay between retries. This handles transient resets
    like WinError 10054 without us manually re-running the script.
    """
    session = requests.Session()
    retry_strategy = Retry(
        total=5,                       # retry up to 5 times
        backoff_factor=1.5,            # wait 1.5s, 3s, 4.5s... between retries
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"],
    )
    adapter = HTTPAdapter(max_retries=retry_strategy)
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    session.headers.update(HEADERS)
    return session


def get_image_filenames(session, category, limit=8):
    url = "https://commons.wikimedia.org/w/api.php"
    params = {
        "action": "query",
        "list": "categorymembers",
        "cmtitle": f"Category:{category}",
        "cmtype": "file",
        "cmlimit": limit,
        "format": "json",
    }
    resp = session.get(url, params=params, timeout=20)
    resp.raise_for_status()
    data = resp.json()
    members = data.get("query", {}).get("categorymembers", [])
    return [m["title"] for m in members]


def get_direct_image_url(session, file_title):
    url = "https://commons.wikimedia.org/w/api.php"
    params = {
        "action": "query",
        "titles": file_title,
        "prop": "imageinfo",
        "iiprop": "url|size|mime",
        "format": "json",
    }
    resp = session.get(url, params=params, timeout=20)
    resp.raise_for_status()
    data = resp.json()
    pages = data.get("query", {}).get("pages", {})
    for page in pages.values():
        imageinfo = page.get("imageinfo")
        if not imageinfo:
            continue
        info = imageinfo[0]
        mime = info.get("mime", "")
        width = info.get("width", 0)
        if "svg" in mime:
            continue
        if width < 600:
            continue
        return info.get("url")
    return None


def download_file(session, url, dest_path):
    resp = session.get(url, timeout=30, stream=True)
    resp.raise_for_status()
    with open(dest_path, "wb") as f:
        for chunk in resp.iter_content(chunk_size=8192):
            f.write(chunk)


def process_place(session, slug, category):
    print(f"\n--- {slug} (category: {category}) ---")
    out_dir = os.path.join(OUTPUT_ROOT, slug)
    os.makedirs(out_dir, exist_ok=True)

    try:
        file_titles = get_image_filenames(session, category, limit=8)
    except Exception as e:
        print(f"  ERROR fetching category list: {e}")
        return

    if not file_titles:
        print(f"  WARNING: No files found for category '{category}'. Skipping.")
        return

    saved = 0
    for title in file_titles:
        if saved >= 3:
            break
        try:
            direct_url = get_direct_image_url(session, title)
        except Exception as e:
            print(f"  ERROR getting URL for {title}: {e}")
            continue

        if not direct_url:
            continue

        ext = direct_url.split(".")[-1].split("?")[0].lower()
        if ext not in ("jpg", "jpeg", "png"):
            continue

        dest_path = os.path.join(out_dir, f"{saved + 1}.{ext}")
        try:
            download_file(session, direct_url, dest_path)
            print(f"  Saved {dest_path}")
            saved += 1
        except Exception as e:
            print(f"  Failed to download {direct_url}: {e}")

        time.sleep(0.8)

    if saved < 3:
        print(f"  WARNING: only got {saved}/3 images for {slug}. You may need to add manually.")


def main():
    session = make_session()
    for slug, category in CATEGORY_MAP.items():
        process_place(session, slug, category)
        time.sleep(1.5)

    print("\nDone. Check frontend/src/assets/images/ for results.")


if __name__ == "__main__":
    main()