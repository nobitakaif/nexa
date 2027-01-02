# from playwright.sync_api import sync_playwright

# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False)
#     page = browser.new_page()
#     page.goto("https://www.youtube.com", wait_until="domcontentloaded")
#     print("Title:", page.title())

    
#     search = page.locator('input[name="search_query"]').first
#     search.wait_for(state="visible", timeout=15000)

#     search.fill("some")
#     page.keyboard.press("Enter")

#     page.wait_for_timeout(3000)
#     print("After search, URL:", page.url)

#     browser.close()








from playwright.async_api import async_playwright

BRAVE = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
page = None  # current tab
context = None

async def start():
    global context, page
    p = await async_playwright().start()
    context = await p.chromium.launch_persistent_context(
        "agent-profile", executable_path=BRAVE, headless=False, no_viewport=True)
    page = context.pages[0]

async def open_tab(url: str):
    global page
    page = await context.new_page()
    await page.goto(url)

async def read_page():
    """List visible elements with an id for each."""
    await page.wait_for_timeout(2000)
    return await page.evaluate("""() =>
      [...document.querySelectorAll('input,textarea,button,a')]
        .filter(e => e.checkVisibility())
        .slice(0, 150)
        .map((e, i) => {
          e.setAttribute('data-agent-id', i);
          const label = e.ariaLabel || e.placeholder || e.innerText || '';
          return `${i} ${e.tagName} ${label.trim().slice(0, 80)}`;
        }).join('\\n')""")

async def type_text(id: int, text: str):
    box = page.locator(f'[data-agent-id="{id}"]')
    await box.fill(text)
    await box.press("Enter")

async def click(id: int):
    await page.locator(f'[data-agent-id="{id}"]').click()
    
    

import asyncio

async def main():
    await start()
    await open_tab("https://www.youtube.com")

    print(await read_page())
    box = int(input("Number of the search box: "))
    await type_text(box, "lofi songs")

    print(await read_page())
    video = int(input("Number of a video title: "))
    await click(video)

    await asyncio.to_thread(input, "Press Enter to close...")
    await context.close()
asyncio.run(main())