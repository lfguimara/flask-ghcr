# Prática: GHCR — Flask + Docker

Aplicação simples em **Python + Flask**, empacotada em uma imagem **Docker** e publicada no **GitHub Container Registry (GHCR)**.

## Estrutura
- `app.py` — aplicação Flask
- `requirements.txt` — dependências
- `Dockerfile` — criação da imagem Docker

## Rota
- `GET /` → exibe a mensagem **Prática: GHCR**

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
3. testa o container (verifica a mensagem na rota `/`);
4. envia a imagem para `ghcr.io/lfguimara/flask-ghcr`.

## Baixar a imagem publicada
```bash
docker pull ghcr.io/lfguimara/flask-ghcr:latest
docker run -p 5000:5000 ghcr.io/lfguimara/flask-ghcr:latest
```
