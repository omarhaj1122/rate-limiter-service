# 1. Base Image
FROM python:3.11-slim

# 2. Prevent Python from writing .pyc files and enable unbuffered logging
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. Set Working Directory
WORKDIR /app

# 4. Copy Dependencies list first (for optimal layer caching)
COPY requirements.txt .

# 5. Install Dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 6. Copy Application Code
COPY . .

# 7. Expose FastAPI Port
EXPOSE 8000

# 8. Production Startup Command
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
