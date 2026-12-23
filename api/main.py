"""
API REST — Analyse de sentiment et assistant RAG local.

TP3 : classification des sentiments.
TP7 : recherche documentaire et génération avec citations.

Lancement : uvicorn api.main:app --port 8000
Documentation : http://localhost:8000/docs
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from api.model import load_model
from api.schemas import HealthResponse, PredictRequest, PredictResponse
from api.rag_router import router as rag_router
from rag.generate import RagPipeline


# Configuration des journaux
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

logger = logging.getLogger("sentiment_api")


# Cycle de vie de l'application
@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Démarrage de l'API...")

    # Initialisation du modèle de sentiment
    app.state.classifier = load_model()

    logger.info(
        "Modèle de sentiment chargé : %s",
        app.state.classifier.model_name,
    )

    # Initialisation du pipeline RAG (TP7)
    logger.info("Initialisation du pipeline RAG...")

    app.state.rag = RagPipeline()

    logger.info("Pipeline RAG initialisé avec succès.")

    try:
        yield
    finally:
        logger.info("Arrêt de l'API.")


# Création de l'application FastAPI
app = FastAPI(
    title="Sentiment Analysis & RAG API",
    description=(
        "API de classification des sentiments et assistant "
        "documentaire RAG avec citations vérifiées."
    ),
    version="1.0.0",
    lifespan=lifespan,
)


# Configuration CORS — développement local
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Intégration des routes RAG (TP7)
app.include_router(rag_router)


# Récupération du modèle de sentiment
def _classifier():
    clf = getattr(app.state, "classifier", None)

    if clf is None:
        raise HTTPException(
            status_code=503,
            detail="Modèle de sentiment non disponible",
        )

    return clf


# Route d'accueil
@app.get("/", summary="Accueil")
async def root():
    return {
        "message": "Sentiment Analysis API",
        "docs": "/docs",
        "health": "/health",
    }


# Vérification de l'état du modèle de sentiment
@app.get(
    "/health",
    response_model=HealthResponse,
    summary="Santé de l'API",
)
async def health_check():
    return {
        "status": "OK",
        "model": _classifier().model_name,
    }


# Prédiction du sentiment
@app.post(
    "/predict",
    response_model=PredictResponse,
    summary="Classifier un texte",
)
async def predict(request: PredictRequest):
    """
    Analyse le sentiment d'un texte.

    422 : texte invalide.
    503 : modèle non disponible.
    500 : erreur interne.
    """

    clf = _classifier()

    try:
        result = clf.predict(request.text)

    except Exception:
        logger.exception("Erreur lors de la prédiction")

        raise HTTPException(
            status_code=500,
            detail="Erreur interne du serveur",
        ) from None

    logger.info(
        "Prédiction : %r -> %s (%.2f)",
        request.text[:50],
        result["label"],
        result["score"],
    )

    return result


# Lancement direct de l'application
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "api.main:app",
        host="0.0.0.0",
        port=8000,
        log_level="info",
    )
