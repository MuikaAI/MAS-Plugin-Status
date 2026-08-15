from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape
from playwright.async_api import async_playwright

TEMPLATE_DIR = Path(__file__).parent / "template"
CSS_FILE = Path(__file__).parent / "static" / "css" / "output.css"


async def render_status(info: dict[str, str]) -> bytes:
    """Render the unchanged Tailwind template through Playwright."""
    environment = Environment(
        loader=FileSystemLoader(str(TEMPLATE_DIR)), autoescape=select_autoescape()
    )
    template = environment.get_template("index.html.jinja")
    html = template.render(**info, inline_css=CSS_FILE.read_text(encoding="utf-8"))
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch()
        page = await browser.new_page(
            viewport={"width": 450, "height": 10}, device_scale_factor=2
        )
        await page.set_content(html, wait_until="networkidle")
        image = await page.screenshot(full_page=True, type="png")
        await browser.close()
    return image
