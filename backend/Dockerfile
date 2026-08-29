FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update && apt-get install -y \
    gcc \
    ffmpeg \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy only requirements first (better Docker caching)
COPY backend/requirements.txt ./backend/requirements.txt

RUN pip install --upgrade pip && \
    pip install --no-cache-dir -r backend/requirements.txt

# Copy the complete project
COPY . .

EXPOSE 8000

# Apply transactional Alembic upgrades before accepting requests. This is
# idempotent once the database is at head and preserves existing records.
CMD ["sh", "-c", "alembic -c /app/alembic.ini upgrade head && exec uvicorn backend.app:app --host 0.0.0.0 --port 8000"]
