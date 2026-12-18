import asyncio
import sys
from playwright.async_api import async_playwright

sys.stdout.reconfigure(line_buffering=True)

PROXIES = [
    "us-nj.stealthtunnel.net:6060:o0i6f039le1bozi:62B358D4-5ED7-E14C-A931-1D1381A738E6",
    "175.29.135.7:5433:5K05CT880J2D:VE1MSDRGFDZB",
    "175.29.133.8:5433:799JRELTBPAE:F7BQ7D3EQSQA",
    "ca-mon.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "ca.stealthtunnel.net:6060:o0i6f039le1bozi:62B358D4-5ED7-E14C-A931-1D1381A738E6",
    "34.43.46.91:443:kdkayekb:4jfl88kr05ci",
    "34.43.46.91:80:kdkayekb:4jfl88kr05ci",
    "ch-zur.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
    "in-ban.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
    "kr-seo.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
    "in-ban.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "103.204.108.142:12345:naveed:Qwerty_123ABC",
    "fr-par.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "196.244.48.126:12345:naveed:Qwerty_123ABC",
    "196.244.48.26:12345:naveed:Qwerty_123ABC",
    "se-sto.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
    "za-joh.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
    "za-joh.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "us-nyc.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "se-sto.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "ca-tor.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "pl-tor.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
    "pl-tor.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "uk-lon.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "ca-mon.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
    "fr-par.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
    "it-mil.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "it-mil.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
    "uk-lon.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
    "se-kis.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
    "us-nyc.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
    "jp-tok.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
    "ca-tor.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
    "de-fra.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
    "de-fra.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "ch-zur.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "de-ber.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "de-ber.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
    "es-mad.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "es-mad.pvdata.host:8080:g2rTXpNfPdcw2fzGtWKp62yH:nizar1elad2",
    "se-kis.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
    "se-got.pvdata.host:8080:xdTAwxgHVvgQATDpCQExmfYY:Nirvana12",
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
                    "--disable-gpu", "--disable-extensions",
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
                resp = await page.goto(TARGET, wait_until="domcontentloaded", timeout=60000)
                elapsed = round(asyncio.get_event_loop().time() - t0, 2)
                status = resp.status if resp else 0
                return {"proxy": proxy_str, "ok": status == 200, "status": status, "elapsed": elapsed}
            finally:
                await browser.close()
    except Exception as e:
        return {"proxy": proxy_str, "ok": False, "error": str(e)[:80]}

async def main():
    results = []
    for i, p in enumerate(PROXIES, 1):
        r = await test_proxy(p)
        results.append(r)
        emoji = "🟢" if r["ok"] else "🔴"
        host = p.split(":")[0]
        if r["ok"]:
            print(f"{emoji} [{i}/{len(PROXIES)}] {host} → status={r.get('status')}, time={r.get('elapsed')}s", flush=True)
        else:
            print(f"{emoji} [{i}/{len(PROXIES)}] {host} → {r.get('error', 'failed')[:60]}", flush=True)
    
    alive = [r for r in results if r["ok"]]
    print(f"\n{'='*50}")
    print(f"🟢 Alive: {len(alive)} / {len(PROXIES)}")
    print(f"{'='*50}")
    
    # اطبع البروكسيات الشغالة فقط
    print("\n✅ Working proxies:")
    for r in alive:
        print(f"  {r['proxy']}  ({r['elapsed']}s)")

if __name__ == "__main__":
    asyncio.run(main())
