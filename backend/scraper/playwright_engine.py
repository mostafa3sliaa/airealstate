from playwright.async_api import async_playwright
import asyncio
from bs4 import BeautifulSoup

class PlaywrightScraper:
    def __init__(self, headless: bool = True):
        self.headless = headless

    async def scrape_url(self, url: str) -> list[str]:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=self.headless)
            context = await browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                viewport={"width": 1920, "height": 1080}
            )
            page = await context.new_page()
            
            try:
                # الذهاب للرابط ومحاكاة التصفح
                await page.goto(url, wait_until="domcontentloaded", timeout=30000)
                await page.wait_for_timeout(2000) # انتظار تحميل الجافاسكريبت
                
                # النزول لأسفل الصفحة لتحميل المزيد من البيانات إذا وجد
                for _ in range(3):
                    await page.evaluate("window.scrollBy(0, window.innerHeight)")
                    await page.wait_for_timeout(1000)
                
                # استخراج المحتوى
                content = await page.content()
                soup = BeautifulSoup(content, 'html.parser')
                
                # هذا نموذج عام لاستخراج النصوص الطويلة نسبياً
                # في بيئة حقيقية يجب تخصيص الـ CSS Selectors حسب الموقع
                texts = []
                for p_tag in soup.find_all(['p', 'span', 'div', 'article']):
                    text = p_tag.get_text(separator=' ', strip=True)
                    # تصفية النصوص القصيرة لتجنب أزرار القائمة وغيرها
                    if len(text) > 30 and len(text.split()) > 5:
                        texts.append(text)
                
                # إزالة التكرار
                return list(set(texts))
                
            except Exception as e:
                print(f"Error scraping {url}: {e}")
                return []
            finally:
                await browser.close()
