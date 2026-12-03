# Flask + Docker + GHCR

Aplicação simples em **Python + Flask**, empacotada em uma imagem **Docker** e publicada no **GitHub Container Registry (GHCR)**.

## Rotas
- `GET /` → mensagem de boas-vindas
- `GET /health` → `{"status": "ok"}`

## Rodar localmente com Docker
```bash
docker build -t flask-ghcr .
docker run -p 5000:5000 flask-ghcr
```
Acesse http://localhost:5000

## Publicação no GHCR
A cada push na branch `main`, o workflow `.github/workflows/docker-ghcr.yml`:
1. faz login no GHCR com o `GITHUB_TOKEN`;
2. cria a imagem com as tags `latest` e o SHA do commit;
3. testa o container (`/health`);
4. envia a imagem para `ghcr.io/<usuario>/<repositorio>`.

## Baixar a imagem publicada
```bash
docker pull ghcr.io/<usuario>/<repositorio>:latest
docker run -p 5000:5000 ghcr.io/<usuario>/<repositorio>:latest
```
