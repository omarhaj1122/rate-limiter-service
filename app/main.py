from fastapi import FastAPI, HTTPException, Request, status
from app.storage.memory_store import MemoryStore

app = FastAPI(
    title="High-Throughput Rate Limiter Service",
    version="1.0.0"
)

# إنشاء Store عام بسعة 5 توكنز وتدفق توكن واحدة كل ثانية لكل IP
store = MemoryStore(default_capacity=5.0, default_refill_rate=1.0)

@app.get("/")
def read_root():
    return {"message": "Rate Limiter Engine is up and running!"}

@app.get("/api/v1/resource")
def get_protected_resource(request: Request):
    """
    Endpoint محمية بنظام Rate Limiting مخصص لكل Client IP.
    """
    # استخراج IP العميل من الـ Request
    client_ip = request.client.host if request.client else "unknown"
    
    # جلب الـ Bucket الخاص بهذا الـ IP
    bucket = store.get_bucket(client_ip)
    
    # فحص الـ Rate Limit
    if not bucket.allow_request():
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail=f"Rate limit exceeded for IP: {client_ip}. Please slow down."
        )
    
    return {
        "status": "success",
        "client_ip": client_ip,
        "data": "Here is your protected high-value data!"
    }
