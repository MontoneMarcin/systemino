"""Screenshots of every page in scope, light and dark, desktop and mobile. Needs Playwright with Chromium
(pip install playwright && playwright install chromium). Used by the review step; verify.py does not depend on it."""
import sys, json, asyncio, pathlib

async def run(brand_dir):
    from playwright.async_api import async_playwright
    brand_dir = pathlib.Path(brand_dir).resolve()
    B = json.loads((brand_dir / 'brand.json').read_text())
    cov = json.loads((pathlib.Path(__file__).resolve().parent.parent / 'references' / 'coverage.json').read_text())
    pages = [p for p in B['scope']['pages'] if p in cov and 'via' not in cov[p]]
    out = brand_dir / 'out' / 'screenshots'; out.mkdir(parents=True, exist_ok=True)
    slug = ''.join(c for c in B['meta']['slug'].lower() if c.isalnum())[:12] or 'brand'
    modes = ['light', 'dark'] if B['scope'].get('dark_mode', True) else ['light']
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        for width, height, tag in [(1440, 900, 'desktop'), (390, 844, 'mobile')]:
            for mode in modes:
                ctx = await b.new_context(viewport={'width': width, 'height': height})
                await ctx.add_init_script(f"try{{localStorage.setItem('cb{slug}_theme', JSON.stringify({{accent:'',radius:'brand',mode:'{mode}'}}))}}catch(e){{}}")
                pg = await ctx.new_page()
                for name in pages:
                    await pg.goto((brand_dir / 'out' / 'storefront.html').as_uri() + '#' + name); await pg.reload(); await pg.wait_for_timeout(800)
                    await pg.screenshot(path=str(out / f'{name}-{tag}-{mode}.png'))
                await ctx.close()
        await b.close()
    print(f'screenshots: {len(pages) * 2 * len(modes)} files in out/screenshots/')

if __name__ == '__main__':
    asyncio.run(run(sys.argv[1]))
