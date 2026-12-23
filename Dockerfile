# AgentTrial in one container: build the web app, then serve it with the Python API.
#   docker build -t agenttrial .
#   docker run -p 8000:8000 --env-file .env -e AGENTTRIAL_PUBLIC_URL=http://localhost:8000 agenttrial

# 1. Build the frontend (web/dist)
FROM node:22-slim AS web
WORKDIR /web
COPY web/package.json web/package-lock.json ./
RUN npm ci
COPY web/ ./
RUN npm run build

# 2. Python API + engine, serving web/dist
FROM python:3.13-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY src/ src/
COPY data/ data/
COPY --from=web /web/dist web/dist
RUN useradd --create-home agenttrial && mkdir -p results .cache && chown agenttrial results .cache
USER agenttrial
EXPOSE 8000
# One worker on purpose: scans, progress and sign-ins live in this process's memory.
CMD ["python", "-m", "uvicorn", "api.app:app", "--app-dir", "src", "--host", "0.0.0.0", "--port", "8000", "--workers", "1"]
