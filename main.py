import json
import random
import re
import sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(line_buffering=True)

BASE = "https://supportesd.org"
CAMPAIGN_ID = "esdallas-TEF-campaign"
USER_AGENT = "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36"


def debug_page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--no-sandbox", "--disable-dev-shm-usage"])
        context = browser.new_context(user_agent=USER_AGENT, viewport={"width": 390, "height": 844}, locale="en-US")
        page = context.new_page()

        print(f"[+] Opening {BASE}/campaigns/{CAMPAIGN_ID}/give/step-3...")
        page.goto(f"{BASE}/campaigns/{CAMPAIGN_ID}/give/step-3", wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(5000)

        # ─── كل الـ iframes ───
        print("\n=== ALL IFRAMES ===")
        iframes = page.query_selector_all("iframe")
        print(f"Found {len(iframes)} iframes in main page")

        for i, iframe in enumerate(iframes):
            attrs = iframe.evaluate("el => Object.fromEntries(Array.from(el.attributes).map(a => [a.name, a.value]))")
            print(f"\nIframe {i}:")
            print(f"  attrs: {json.dumps(attrs, indent=2)}")

        # ─── كل الـ frames في page ───
        print("\n=== ALL FRAMES (page.frames) ===")
        for i, frame in enumerate(page.frames):
            print(f"\nFrame {i}:")
            print(f"  name: {frame.name!r}")
            print(f"  url: {frame.url[:200]}")
            print(f"  is_detached: {frame.is_detached()}")

            # اطبع الـ inputs في كل frame
            try:
                inputs = frame.query_selector_all("input")
                if inputs:
                    print(f"  inputs ({len(inputs)}):")
                    for inp in inputs[:10]:
                        attrs = inp.evaluate("el => Object.fromEntries(Array.from(el.attributes).map(a => [a.name, a.value]))")
                        print(f"    {json.dumps(attrs)}")
            except Exception as e:
                print(f"  inputs error: {e}")

        # ─── كل الـ text في الصفحة ───
        print("\n=== PAGE TEXT (first 3000 chars) ===")
        print(page.inner_text("body")[:3000])

        # ─── كل الـ buttons ───
        print("\n=== ALL BUTTONS ===")
        buttons = page.query_selector_all("button, input[type='submit']")
        for b in buttons[:20]:
            try:
                attrs = b.evaluate("el => Object.fromEntries(Array.from(el.attributes).map(a => [a.name, a.value]))")
                text = b.inner_text()[:100] if b.inner_text() else ""
                print(f"  {b.evaluate('el => el.tagName')} text={text!r} attrs={json.dumps(attrs)}")
            except:
                pass

        browser.close()


if __name__ == "__main__":
    debug_page()
