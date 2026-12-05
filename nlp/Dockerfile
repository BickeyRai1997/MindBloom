FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
# Train the models during the build so nothing has to be run by hand
RUN python train.py
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8001"]
