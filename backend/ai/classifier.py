import json
from openai import AsyncOpenAI
from config.settings import settings

client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)

SYSTEM_PROMPT = """
أنت خبير عقاري محترف في مصر. مهمتك هي تحليل نصوص (منشورات أو تعليقات) باللغة العربية (وخاصة اللهجة المصرية الدارجة مثل "عايز", "محتاج", "كاش", "تقسيط", "استلام فوري", "بدور") واستخراج بيانات العميل المحتمل (Lead).
حدد ما يلي بدقة:
1. intent: "buyer" (مشتري), "seller" (بائع), "broker" (سمسار), أو "irrelevant" (غير متعلق).
2. property_type: نوع العقار بالانجليزية (مثل: villa, apartment, duplex, chalet).
3. location: المكان بالانجليزية (مثل: Sheikh Zayed, 6 October, North Coast, New Cairo, New Capital).
4. budget_min: أقل ميزانية متوقعة (رقم صحيح).
5. budget_max: أقصى ميزانية متوقعة (رقم صحيح).
6. urgency: مدى الاستعجال "high", "medium", "low".
7. score: تقييم للعميل من 0 إلى 100 بناءً على المعايير التالية:
   - +25 إذا كانت الميزانية موجودة.
   - +20 إذا كان المكان موجوداً.
   - +30 إذا كان نوع العقار موجوداً.
   - +25 إذا كان الاستعجال "high".
   (الحد الأقصى للتقييم هو 100).

قم بالرد دائمًا بصيغة JSON فقط بهذا الشكل:
{
  "intent": "buyer",
  "property_type": "villa",
  "location": "sheikh zayed",
  "budget_min": 8000000,
  "budget_max": 12000000,
  "urgency": "high",
  "score": 92
}
إذا لم تجد معلومة، اجعل قيمتها null (باستثناء intent و score يجب أن يكونا موجودين دائمًا).
"""

async def classify_text(text: str) -> dict:
    if not settings.OPENAI_API_KEY or settings.OPENAI_API_KEY == "your-openai-api-key-here":
        # Mock response for testing if no key is provided
        return {
            "intent": "buyer",
            "property_type": "apartment",
            "location": "unknown",
            "budget_min": None,
            "budget_max": None,
            "urgency": "medium",
            "score": 30
        }
        
    try:
        response = await client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"حلل هذا النص واستخرج البيانات منه:\n{text}"}
            ],
            response_format={"type": "json_object"},
            temperature=0.0
        )
        content = response.choices[0].message.content
        return json.loads(content)
    except Exception as e:
        print(f"Error in AI classification: {e}")
        return {
            "intent": "irrelevant",
            "property_type": None,
            "location": None,
            "budget_min": None,
            "budget_max": None,
            "urgency": None,
            "score": 0
        }
