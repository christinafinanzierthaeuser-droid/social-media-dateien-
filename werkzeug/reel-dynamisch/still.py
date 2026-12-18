import asyncio,sys
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    br=await p.chromium.launch(); pg=await br.new_page(viewport={"width":1080,"height":1920})
    await pg.goto("file:///home/claude/dyn/"+sys.argv[1]+""); await pg.wait_for_timeout(300)
    for t in sys.argv[2:]:
      await pg.evaluate(f"R({t})"); await pg.screenshot(path=f"s_{t}.jpg",type="jpeg",quality=80)
    await br.close()
asyncio.run(m())
