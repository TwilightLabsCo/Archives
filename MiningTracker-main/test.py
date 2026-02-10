import asyncio
from playwright.async_api import async_playwright
import requests
import time

# Discord webhook URL
WEBHOOK_URL = 'XYZ'

# The URL of the stats page
TARGET_URL = 'XYZ'

async def screenshot_page():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(viewport={"width": 1280, "height": 720})
        page = await context.new_page()
        await page.goto(TARGET_URL)
        await page.wait_for_timeout(5000)  # Wait for data to load (5s)

        # Screenshot full page
        await page.screenshot(path='stats.png', full_page=True)
        await browser.close()

def send_to_discord(image_path='stats.png'):
    with open(image_path, 'rb') as f:
        payload = {
            'content': '📊 Stats Update'
        }
        files = {
            'file': f
        }
        requests.post(WEBHOOK_URL, data=payload, files=files)

async def main_loop():
    while True:
        try:
            await screenshot_page()
            send_to_discord()
            print("Sent screenshot to Discord.")
        except Exception as e:
            print(f"Error: {e}")
        time.sleep(5)  # Wait 5 seconds before next capture

if __name__ == "__main__":
    asyncio.run(main_loop())
