# 1. Select Python base image
FROM python:3.12-slim

# 2. Set working directory
WORKDIR /app

# 3. Copy project files
COPY . .

# 4. Install project dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Expose FastAPI port
EXPOSE 8000

# 6. Start FastAPI application
CMD ["python", "-m", "uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]