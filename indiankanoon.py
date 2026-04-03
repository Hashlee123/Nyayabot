# indiankanoon.py
import logging
import time
from playwright.sync_api import sync_playwright

logger = logging.getLogger(__name__)


def scrape_indiankanoon(query: str) -> str:
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            page.set_extra_http_headers({
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
                "Accept-Language": "en-US,en;q=0.9",
            })

            encoded_query = query.replace(" ", "+")
            search_url = f"https://indiankanoon.org/search/?formInput={encoded_query}"

            print(f"Opening: {search_url}")
            page.goto(search_url, wait_until="domcontentloaded", timeout=30000)
            time.sleep(3)

            # Get page HTML for debugging
            html = page.content()
            print(f"Page loaded. HTML length: {len(html)}")

            # Try multiple selectors for results
            result_links = []

            # Selector 1: standard result divs
            results = page.query_selector_all(".result")
            print(f"Found {len(results)} results with .result selector")

            for result in results[:3]:
                link = result.query_selector("a")
                if link:
                    href = link.get_attribute("href")
                    if href and "/doc/" in href:
                        full_url = f"https://indiankanoon.org{href}"
                        result_links.append(full_url)
                        print(f"Found link: {full_url}")

            # Selector 2: if no results found try generic links
            if not result_links:
                print("Trying generic link selector...")
                all_links = page.query_selector_all("a[href*='/doc/']")
                for link in all_links[:3]:
                    href = link.get_attribute("href")
                    full_url = f"https://indiankanoon.org{href}"
                    result_links.append(full_url)
                    print(f"Found link: {full_url}")

            if not result_links:
                print("No links found at all!")
                browser.close()
                return "No results found on IndiaKanoon."

            # Scrape each document
            all_content = []
            for url in result_links[:2]:
                try:
                    print(f"Scraping: {url}")
                    page.goto(url, wait_until="domcontentloaded", timeout=30000)
                    time.sleep(2)

                    # Try multiple selectors for content
                    content_text = ""

                    # Try #judgments first
                    judgment_el = page.query_selector("#judgments")
                    if judgment_el:
                        content_text = judgment_el.inner_text()[:2000]
                        print(f"Got content from #judgments: {len(content_text)} chars")

                    # Try .judgments class
                    if not content_text:
                        judgment_el = page.query_selector(".judgments")
                        if judgment_el:
                            content_text = judgment_el.inner_text()[:2000]
                            print(f"Got content from .judgments: {len(content_text)} chars")

                    # Try full body text as last resort
                    if not content_text:
                        body = page.query_selector("body")
                        if body:
                            content_text = body.inner_text()[:2000]
                            print(f"Got content from body: {len(content_text)} chars")

                    if content_text:
                        all_content.append(
                            f"SOURCE: {url}\nCONTENT: {content_text}"
                        )

                except Exception as e:
                    print(f"Error scraping {url}: {e}")
                    continue

            browser.close()

            if not all_content:
                return "Could not extract content from IndiaKanoon pages."

            return "\n\n---\n\n".join(all_content)

    except Exception as e:
        logger.error(f"Playwright error: {e}")
        return f"Scraping failed: {e}"


def get_relevant_cases(query: str, max_cases: int = 3) -> list[dict]:
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            encoded_query = query.replace(" ", "+")
            search_url = f"https://indiankanoon.org/search/?formInput={encoded_query}"
            page.goto(search_url, wait_until="domcontentloaded", timeout=30000)
            time.sleep(2)

            cases = []

            # Get all doc links
            all_links = page.query_selector_all("a[href*='/doc/']")
            for link in all_links[:max_cases]:
                href = link.get_attribute("href")
                title = link.inner_text().strip()
                url = f"https://indiankanoon.org{href}"

                if title and len(title) > 5:
                    cases.append({
                        "title": title,
                        "court": "IndiaKanoon",
                        "url": url,
                        "snippet": "Click to read full case on IndiaKanoon."
                    })

            browser.close()
            return cases

    except Exception as e:
        logger.error(f"Case fetch error: {e}")
        return []