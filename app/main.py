from fastapi import FastAPI

app = FastAPI(title="cicd-demo", version="1.0.0")


@app.get("/health")
def health():
    """Endpoint de health check — usado por orquestradores e monitoramento
    para saber se a aplicacao esta no ar (disponibilidade)."""
    return {"status": "ok"}


@app.get("/soma")
def soma(a: int, b: int):
    """Endpoint de exemplo, so para ter algo testavel."""
    return {"resultado": a + b}
