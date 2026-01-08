FROM python:3.11-slim

WORKDIR /app

# system deps for some libs (if needed later)
RUN apt-get update && apt-get install -y git build-essential libsndfile1 && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

COPY src/ ./src
COPY .env ./

EXPOSE 8501

CMD ["streamlit", "run", "src/app.py", "--server.port=8501", "--server.address=0.0.0.0"]
