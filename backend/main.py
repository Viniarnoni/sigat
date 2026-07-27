import sys
import os

# Define a raiz absoluta do projeto como prioridade zero de importação
root_path = os.path.abspath("C:/sigat/backend")
if root_path not in sys.path:
    sys.path.insert(0, root_path)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.api import api_router
from app.core.version import __version__

app = FastAPI(title="SIGAT API", version=__version__)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "SIGAT API ativa e integrada", "version": __version__}


@app.get("/version")
def version():
    return {"backend": __version__, "api": "v1"}


@app.get("/health")
def health():
    return {"status": "ok", "version": __version__}