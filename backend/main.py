import os
from datetime import datetime, timedelta

import requests
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

BASE_DIR = os.path.dirname(__file__)
FRONTEND_DIR = os.path.join(BASE_DIR, "..", "frontend")
ENV_PATH = os.path.join(BASE_DIR, ".env")

load_dotenv(ENV_PATH)  # Loads NASA_API_KEY from backend/.env

NASA_API_KEY = os.getenv("NASA_API_KEY")
NASA_APOD_URL = "https://api.nasa.gov/planetary/apod"

if not NASA_API_KEY:
    # Falhar cedo se a chave não for encontrada
    raise RuntimeError("NASA_API_KEY não encontrada no arquivo backend/.env")


app = FastAPI(title="NASA APOD Aniversário API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # em produção, restrinja para o domínio do frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def serve_index():
    """Serve o arquivo index.html do frontend."""
    index_path = os.path.join(FRONTEND_DIR, "index.html")
    return FileResponse(index_path)


@app.get("/style.css")
def serve_css():
    css_path = os.path.join(FRONTEND_DIR, "style.css")
    return FileResponse(css_path)


@app.get("/script.js")
def serve_js():
    js_path = os.path.join(FRONTEND_DIR, "script.js")
    return FileResponse(js_path)


@app.get("/apod")
def get_apod_for_date(date: str):
    """
    Recebe uma data (YYYY-MM-DD) e retorna os dados da APOD para essa data.
    """
    try:
        requested_date = datetime.strptime(date, "%Y-%m-%d").date()
    except ValueError:
        raise HTTPException(status_code=400, detail="Data inválida. Use o formato YYYY-MM-DD.")

    # A APOD só existe a partir de 1995-06-16; se o aniversário for antes,
    # usamos essa primeira data disponível para garantir que sempre haja uma imagem.
    first_apod = datetime(1995, 6, 16).date()
    if requested_date < first_apod:
        requested_date = first_apod

    # Também evitamos datas no futuro
    today = datetime.utcnow().date()
    if requested_date > today:
        requested_date = today

    # Tentativa com fallback: se a NASA devolver 404 para a data,
    # vamos voltando até 3 dias para trás para tentar achar uma imagem.
    last_response = None
    current_date = requested_date

    for _ in range(3):
        params = {
            "api_key": NASA_API_KEY,
            "date": current_date.isoformat(),
        }

        try:
            resp = requests.get(NASA_APOD_URL, params=params, timeout=10, verify=False)
        except requests.RequestException:
            raise HTTPException(status_code=503, detail="Erro ao contactar a API da NASA.")

        last_response = resp

        if resp.status_code == 404:
            # Tenta o dia anterior
            current_date = current_date - timedelta(days=1)
            continue

        if resp.status_code != 200:
            # Tenta extrair uma mensagem mais amigável da resposta da NASA
            try:
                err = resp.json()
                msg = err.get("error", {}).get("message") or err.get("msg") or resp.text
            except ValueError:
                msg = resp.text

            raise HTTPException(
                status_code=resp.status_code,
                detail=f"Erro da API da NASA: {msg}",
            )

        # Sucesso
        data = resp.json()
        break
    else:
        # Se sair do loop sem sucesso e a última resposta for 404,
        # devolvemos um erro mais claro.
        if last_response is not None and last_response.status_code == 404:
            raise HTTPException(
                status_code=404,
                detail="Não foi possível encontrar uma imagem próxima dessa data na API da NASA.",
            )
        raise HTTPException(status_code=502, detail="Erro inesperado ao consultar a API da NASA.")

    # Garantir que sempre retornamos apenas os campos que nos interessam
    return {
        "date": data.get("date"),
        "title": data.get("title"),
        "explanation": data.get("explanation"),
        "media_type": data.get("media_type"),
        "url": data.get("url"),
        "hdurl": data.get("hdurl"),
    }


@app.get("/health")
def health():
    return {"status": "ok"}

