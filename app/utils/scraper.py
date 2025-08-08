# app/utils/scraper.py
import requests
from bs4 import BeautifulSoup
from requests.exceptions import RequestException

def scrape_chapters(url: str) -> list[dict]:
    headers = {'User-Agent': 'MudassirBot/1.0'}
    try:
        resp = requests.get(url, headers=headers, timeout=15)
        resp.raise_for_status()
    except RequestException as e:
        raise RuntimeError(f"Network error: {e}")

    soup = BeautifulSoup(resp.text, 'html.parser')
    results = []

    # UrduPoint ke Sunan Abi Dawud page par chapters ka anchor <a> usually 
    # "book_sections" class ke andar hote hain.
    chapter_links = soup.select('div.book_sections a')

    if not chapter_links:
        # Backup: agar upar ka selector match na kare to saare <a> check kare
        chapter_links = soup.select('a')

    for tag in chapter_links:
        title = tag.get_text(strip=True)
        href = tag.get('href')
        if not title or not href:
            continue
        full_url = href if href.startswith('http') else requests.compat.urljoin(url, href)
        results.append({'title': title, 'url': full_url})

    if not results:
        raise RuntimeError("No chapters found on page — selectors may need update.")

    return results
