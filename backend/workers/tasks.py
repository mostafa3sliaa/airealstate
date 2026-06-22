from workers.celery_app import celery_app
from models.database import SessionLocal
from services.lead_service import LeadService
from asgiref.sync import async_to_sync

@celery_app.task(name="tasks.scrape_scheduled_urls")
def scrape_scheduled_urls(platform: str, url: str):
    db = SessionLocal()
    try:
        service = LeadService(db)
        # تشغيل الدالة غير المتزامنة داخل بيئة Celery المتزامنة
        result = async_to_sync(service.process_url)(platform, url)
        return result
    except Exception as e:
        print(f"Error in task: {e}")
        return {"status": "error", "message": str(e)}
    finally:
        db.close()
