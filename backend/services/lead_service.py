from sqlalchemy.orm import Session
from models.schema import Source, Post, Lead
from scraper.playwright_engine import PlaywrightScraper
from ai.classifier import classify_text
import asyncio

class LeadService:
    def __init__(self, db: Session):
        self.db = db
        self.scraper = PlaywrightScraper(headless=True)

    async def process_url(self, platform: str, url: str):
        # التأكد من وجود المصدر
        source = self.db.query(Source).filter(Source.url == url).first()
        if not source:
            source = Source(platform=platform, url=url)
            self.db.add(source)
            self.db.commit()
            self.db.refresh(source)

        # سحب النصوص من الرابط
        texts = await self.scraper.scrape_url(url)
        
        leads_created = 0
        for text in texts:
            # التحقق من أن النص لم تتم معالجته مسبقاً (تجنب التكرار)
            existing_post = self.db.query(Post).filter(Post.post_text == text).first()
            if existing_post:
                continue
                
            # حفظ المنشور
            post = Post(source_id=source.id, post_text=text, post_url=url)
            self.db.add(post)
            self.db.commit()
            self.db.refresh(post)
            
            # تحليل النص عبر الذكاء الاصطناعي
            ai_data = await classify_text(text)
            
            # حفظ كعميل محتمل فقط إذا كان المشتري أو البائع (استبعاد السماسرة أو غير المتعلق)
            if ai_data.get("intent") in ["buyer", "seller"]:
                lead = Lead(
                    source_type="post",
                    source_id=post.id,
                    lead_name="مستخدم مجهول", # يجب تطويره لاحقاً لاستخراج الاسم إن وجد
                    intent=ai_data.get("intent"),
                    property_type=ai_data.get("property_type"),
                    location=ai_data.get("location"),
                    budget_min=ai_data.get("budget_min"),
                    budget_max=ai_data.get("budget_max"),
                    urgency=ai_data.get("urgency"),
                    score=ai_data.get("score", 0),
                    contact_link=url,
                    notes=text[:250] + "..." # اقتطاع جزء من النص כמلاحظة
                )
                self.db.add(lead)
                self.db.commit()
                leads_created += 1
                
        return {"status": "success", "url": url, "texts_found": len(texts), "leads_created": leads_created}
