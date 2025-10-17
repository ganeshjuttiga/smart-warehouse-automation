FROM python:3.10
WORKDIR /app
COPY backend.py .
RUN pip install fastapi uvicorn pydantic
EXPOSE 8000
CMD ["uvicorn", "backend:app", "--host", "0.0.0.0", "--port", "8000"]

