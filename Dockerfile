# Imagem base enxuta
FROM python:3.12-slim

# Boas praticas: nao rodar como root
RUN useradd --create-home appuser
WORKDIR /home/appuser/app

# Instala dependencias primeiro (cache de camada)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o codigo
COPY app ./app

USER appuser
EXPOSE 8000

# Health check nativo do Docker
HEALTHCHECK --interval=30s --timeout=3s \
  CMD python -c "import httpx; httpx.get('http://localhost:8000/health').raise_for_status()"

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
