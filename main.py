import asyncio
import json
import sys
from playwright.async_api import async_playwright

sys.stdout.reconfigure(line_buffering=True)

PROXIES = [
    "175.29.135.7:5433:5K05CT880J2D:VE1MSDRGFDZB",
    "us-nyc.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "in-ban.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
    "fr-par.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "jp-tok.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
    "it-mil.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "se-sto.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "es-mad.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "se-got.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "kr-seo.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
]

TARGET = "https://www.andrewscenter.com/donate/"

def parse_proxy(s):
    p = s.split(":")
    if len(p) == 4:
        return {"host": p[0], "port": p[1], "user": p[2], "pass": p[3]}
    return None

async def test_proxy(proxy_str):
    proxy = parse_proxy(proxy_str)
    if not proxy:
        return {"proxy": proxy_str, "ok": False, "error": "invalid format"}
    
    try:
        async with async_playwright() as pw:
            browser = await pw.chromium.launch(
                headless=True,
                args=[
                    "--no-sandbox", "--disable-setuid-sandbox", "--disable-dev-shm-usage",
                    "--disable-gpu", "--disable-extensions", "--single-process", "--no-zygote",
                    f"--proxy-server=http://{proxy['host']}:{proxy['port']}",
                ]
            )
            try:
                ctx = await browser.new_context(
                    proxy={
                        "server": f"http://{proxy['host']}:{proxy['port']}",
                        "username": proxy["user"],
                        "password": proxy["pass"],
                    },
                    user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/137.0.0.0 Safari/537.36",
                    viewport={"width": 1280, "height": 720},
                )
                page = await ctx.new_page()
                t0 = asyncio.get_event_loop().time()
                resp = await page.goto(TARGET, wait_until="domcontentloaded", timeout=30000)
                elapsed = round(asyncio.get_event_loop().time() - t0, 2)
                status = resp.status if resp else 0
                return {"proxy": proxy_str, "ok": status == 200, "status": status, "elapsed": elapsed}
            finally:
                await browser.close()
    except Exception as e:
        return {"proxy": proxy_str, "ok": False, "error": str(e)[:80]}

async def main():
    results = []
    for p in PROXIES:
        r = await test_proxy(p)
        results.append(r)
        emoji = "🟢" if r["ok"] else "🔴"
        print(f"{emoji} {p.split(':')[0]} → {r}", flush=True)
    alive = [r for r in results if r["ok"]]
    print(f"\n🟢 Alive: {len(alive)} / {len(PROXIES)}")

if __name__ == "__main__":
    asyncio.run(main())
