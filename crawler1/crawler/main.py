
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright
import time


URL = "https://www.themoviedb.org/movie/"
OUTPUT_FILE = "movies.html"

async def main():
    async with async_playwright() as p:
        
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()

        await page.goto(URL, wait_until="domcontentloaded")
        await page.wait_for_timeout(3000)

        # Click "Load More"
        button = page.get_by_role("link", name="Load More", exact=True)
        await button.click(timeout=5000)

        # Scroll down repeatedly to trigger lazy loading.
        previous_height = 0
        unchanged_rounds = 0

        start_time = time.perf_counter()
        count = 1
        while unchanged_rounds < 5:
            
            current_height = await page.evaluate(
                "() => document.body.scrollHeight"
            )

            await page.evaluate(
                "() => window.scrollTo(0, document.body.scrollHeight)"
            )
            await page.wait_for_timeout(2000)

            new_height = await page.evaluate(
                "() => document.body.scrollHeight"
            )

            if new_height == previous_height:
                unchanged_rounds += 1
            else:
                unchanged_rounds = 0

            previous_height = new_height

            count += 1

            print(f"\r\033[K{count*20}", end="", flush=True)

        elapsed = time.perf_counter() - start_time
        print(f"\r\033[Kit took {elapsed:.2f} seconds to get {count*20} links", end="", flush=True)

        # Save the rendered HTML.
        html = await page.content()
        Path(OUTPUT_FILE).write_text(html, encoding="utf-8")

        print(f"Saved HTML to {OUTPUT_FILE}")
        await browser.close()
        
asyncio.run(main())
