from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import router
from models.database import Base, engine

# إنشاء الجداول تلقائياً إذا لم تكن موجودة
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="نظام استخراج العملاء العقاريين بالذكاء الاصطناعي",
    description="Real Estate Lead Finder AI",
    version="1.0.0"
)

# إعداد CORS للسماح لتطبيق Next.js بالاتصال
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # في بيئة الإنتاج يجب تحديده برابط الـ Frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api")

@app.get("/")
def read_root():
    return {"message": "مرحباً بك في الواجهة الخلفية لنظام الذكاء الاصطناعي العقاري"}
