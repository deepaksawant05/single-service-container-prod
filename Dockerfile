#Build Stage
FROM python:3.12-slim AS builder

WORKDIR /app

COPY app/requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

#Runtime Stage
FROM python:3.12-slim

#Security: create non-root user
RUN useradd -m appuser

WORKDIR /app

#Copy only what we need
COPY --from=builder /install /usr/local
COPY app/ .

#Environment
ENV PYTHONUNBUFFERED=1
ENV APP_PORT=8080


#Healthcheck
COPY app/healthcheck.py /app/healthcheck.py

HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
  CMD python /app/healthcheck.py

#Drop privileges
USER appuser

EXPOSE 8080

CMD ["python", "main.py"]
