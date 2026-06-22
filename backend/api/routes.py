from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
import os
from models.database import get_db
from models.schema import Lead
from models.pydantic_models import LeadResponse, StatsResponse, ScrapeRequest
from services.lead_service import LeadService
from exports.excel_generator import generate_excel_report

router = APIRouter()

@router.post("/scrape/start")
async def start_scraping(request: ScrapeRequest, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    if not request.target_urls:
        raise HTTPException(status_code=400, detail="يجب توفير روابط للبحث فيها")
        
    lead_service = LeadService(db)
    
    # التنفيذ في الخلفية
    for url in request.target_urls:
        background_tasks.add_task(lead_service.process_url, request.platform, url)
        
    return {"message": f"تم بدء السحب لعدد {len(request.target_urls)} روابط في الخلفية"}

@router.get("/leads", response_model=List[LeadResponse])
def get_leads(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    leads = db.query(Lead).order_by(Lead.created_at.desc()).offset(skip).limit(limit).all()
    return leads

@router.get("/leads/hot", response_model=List[LeadResponse])
def get_hot_leads(skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    leads = db.query(Lead).filter(Lead.score >= 70).order_by(Lead.score.desc()).offset(skip).limit(limit).all()
    return leads

@router.get("/stats", response_model=StatsResponse)
def get_stats(db: Session = Depends(get_db)):
    total = db.query(Lead).count()
    hot = db.query(Lead).filter(Lead.score >= 70).count()
    buyers = db.query(Lead).filter(Lead.intent == "buyer").count()
    sellers = db.query(Lead).filter(Lead.intent == "seller").count()
    
    return StatsResponse(
        total_leads=total,
        hot_leads=hot,
        buyers=buyers,
        sellers=sellers
    )

@router.get("/export/excel")
def export_excel(db: Session = Depends(get_db)):
    file_path = "leads_export.xlsx"
    generate_excel_report(db, file_path)
    
    if os.path.exists(file_path):
        return FileResponse(path=file_path, filename="Real_Estate_Leads.xlsx", media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    raise HTTPException(status_code=500, detail="فشل في إنشاء ملف الإكسيل")
