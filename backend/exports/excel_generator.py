import pandas as pd
from sqlalchemy.orm import Session
from models.schema import Lead

def generate_excel_report(db: Session, file_path: str = "leads_export.xlsx"):
    leads = db.query(Lead).order_by(Lead.score.desc()).all()
    
    data = []
    for lead in leads:
        data.append({
            "الاسم": lead.lead_name,
            "النية": "مشتري" if lead.intent == "buyer" else "بائع" if lead.intent == "seller" else lead.intent,
            "التقييم": lead.score,
            "نوع العقار": lead.property_type,
            "المكان": lead.location,
            "أقل ميزانية": lead.budget_min,
            "أعلى ميزانية": lead.budget_max,
            "رابط التواصل": lead.contact_link,
            "ملاحظات": lead.notes,
            "تاريخ الإضافة": lead.created_at.strftime("%Y-%m-%d %H:%M") if lead.created_at else ""
        })
        
    df = pd.DataFrame(data)
    df.to_excel(file_path, index=False, engine='openpyxl')
    return file_path
