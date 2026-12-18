import asyncio,subprocess
from playwright.async_api import async_playwright
import sys; D=float(sys.argv[2]); FPS=30; N=int(D*FPS)
async def m():
  ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-framerate",str(FPS),"-c:v","mjpeg","-i","-","-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p",sys.argv[3]],stdin=subprocess.PIPE)
  async with async_playwright() as p:
    br=await p.chromium.launch(); pg=await br.new_page(viewport={"width":1080,"height":1920})
    await pg.goto("file:///home/claude/dyn/"+sys.argv[1]+""); await pg.wait_for_timeout(300)
    for i in range(N):
      await pg.evaluate(f"R({i/FPS})")
      ff.stdin.write(await pg.screenshot(type="jpeg",quality=88))
    await br.close()
  ff.stdin.close(); ff.wait()
asyncio.run(m())
