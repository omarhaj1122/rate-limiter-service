import time
from app.core.algorithms import TokenBucket

def test_token_bucket_initial_capacity():
    # باكت سعته 2 وتوكن واحدة بتنزل كل ثانية
    bucket = TokenBucket(capacity=2, refill_rate=1.0)
    
    # أول طلبين مفروض يترد عليهم بـ True
    assert bucket.allow_request() is True
    assert bucket.allow_request() is True
    
    # الطلب الثالث هيترفض لأن التوكنز خلصت
    assert bucket.allow_request() is False

def test_token_bucket_refill():
    bucket = TokenBucket(capacity=1, refill_rate=1.0)
    
    # استهلاك التوكن الوحيدة
    assert bucket.allow_request() is True
    assert bucket.allow_request() is False
    
    # ننتظر ثانية واحدة علشان الباكت يرجع ينزل فيه توكن
    time.sleep(1.1)
    
    # مفروض الطلب يعدي دلوقتي
    assert bucket.allow_request() is True
