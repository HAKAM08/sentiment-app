
#!/usr/bin/env python
"""Prédiction unitaire pour l'application d'analyse de sentiment.

Usage :
    python src/predict.py "Livraison rapide, très satisfait"
    from sentiment_app.predict import predict
"""

import os
import sys
from functools import lru_cache
from pathlib import Path

import joblib


# Racine du projet
RACINE = Path(__file__).resolve().parents[1]


def chemin_modele() -> Path:
    """Détermine le chemin du modèle.

    Si SENTIMENT_MODELE est définie, utilise son chemin.
    Sinon, utilise le modèle présent dans le dépôt.
    """
    return Path(
        os.environ.get("SENTIMENT_MODELE")
        or RACINE / "models" / "sentiment.joblib"
    )


# Chemin du modèle entraîné
MODELE = chemin_modele()


@lru_cache(maxsize=1)
def charger_modele():
    """Charge le modèle une seule fois par processus."""
    if not MODELE.exists():
        raise FileNotFoundError(
            f"Modèle introuvable : {MODELE}. "
            "Lancez python src/train.py ou définissez "
            "la variable SENTIMENT_MODELE."
        )

    return joblib.load(MODELE)


def predict(texte: str) -> dict:
    """Prédit le sentiment d'un texte.

    Retourne :
        {
            "label": "positive" ou "negative",
            "score": float
        }
    """
    if not isinstance(texte, str) or not texte.strip():
        raise ValueError("texte vide")

    pipeline = charger_modele()

    etiquette = pipeline.predict([texte])[0]
    score = float(pipeline.predict_proba([texte]).max())

    return {
        "label": etiquette,
        "score": round(score, 4),
    }


def main() -> int:
    """Permet d'exécuter une prédiction depuis le terminal."""
    if len(sys.argv) < 2:
        print(__doc__)
        return 2

    texte = " ".join(sys.argv[1:])
    resultat = predict(texte)

    print(
        f"{resultat['label']} "
        f"(confiance {resultat['score']:.0%})"
    )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
