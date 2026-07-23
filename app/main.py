from fastapi import FastAPI, HTTPException, status
from app.core.algorithms import TokenBucket

app = FastAPI(
    title="High-Throughput Rate Limiter Service",
    version="1.0.0"
)

# إنشاء باكت عام كـ Demo (سعته 5 طلبات، وبيزيد طلب كل ثانية)
limiter = TokenBucket(capacity=5.0, refill_rate=1.0)

@app.get("/")
def read_root():
    return {"message": "Rate Limiter Engine is up and running!"}

@app.get("/api/v1/resource")
def get_protected_resource():
    """
    Endpoint محمية بنظام الـ Rate Limiting
    """
    if not limiter.allow_request():
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Rate limit exceeded. Too many requests, please slow down."
        )
    
    return {
        "status": "success",
        "data": "Here is your protected high-value data!"
    }
