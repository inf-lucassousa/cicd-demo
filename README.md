# cicd-demo

Pequena API em Python (FastAPI) usada para demonstrar um **pipeline de CI/CD completo**
com GitHub Actions: a cada push, o codigo passa por lint e testes; ao entrar na `main`,
uma imagem Docker e construida e publicada automaticamente no registry.

## O que este repo demonstra

- **Docker**: aplicacao containerizada com Dockerfile seguindo boas praticas (imagem enxuta, usuario nao-root, HEALTHCHECK).
- **CI (Integracao Continua)**: a cada push/PR, lint (`ruff`) e testes (`pytest`) rodam automaticamente.
- **CD (Entrega Continua)**: ao entrar na `main`, a imagem e buildada e publicada no GitHub Container Registry (GHCR).
- **Git**: fluxo com branches e Pull Requests — o pipeline roda nos PRs antes do merge.

---

## Como o pipeline funciona (`.github/workflows/ci-cd.yml`)

O pipeline tem dois jobs encadeados:

**1. `test` — roda sempre (push e PR)**
   - Faz checkout do codigo
   - Configura o Python
   - Instala dependencias
   - Roda o lint (`ruff check`)
   - Roda os testes (`pytest`)

**2. `build-and-push` — so roda se os testes passarem (`needs: test`) e so em push na `main` (`if`)**
   - Faz login no GHCR usando o `GITHUB_TOKEN` (gerado automaticamente, sem precisar configurar segredo)
   - Gera as tags da imagem (uma pelo hash do commit, para rastreabilidade, e `latest`)
   - Builda e publica a imagem

A ideia central: **codigo so vira imagem publicada depois de passar nos testes.**
Isso e o que significa "entrega confiavel e automatizada".

---

## Como subir e ver rodando (passo a passo)

1. Crie um repositorio novo no seu GitHub (ex.: `cicd-demo`).
2. Suba estes arquivos:
   ```bash
   git init
   git add .
   git commit -m "Pipeline de CI/CD com GitHub Actions, Docker e GHCR"
   git branch -M main
   git remote add origin https://github.com/SEU_USUARIO/cicd-demo.git
   git push -u origin main
   ```
3. Abra a aba **Actions** no GitHub — voce vera o pipeline rodando ao vivo.
4. Quando terminar, a imagem aparece na aba **Packages** do seu perfil:
   `ghcr.io/SEU_USUARIO/cicd-demo:latest`

### Testar localmente antes (opcional)
```bash
pip install -r requirements.txt
ruff check .
pytest -v
uvicorn app.main:app --reload   # acesse http://localhost:8000/health
```

### Rodar via Docker (opcional)
```bash
docker build -t cicd-demo .
docker run -p 8000:8000 cicd-demo
```

---

