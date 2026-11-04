# Semaine 6 : le paquet, notes du binôme

## 1. Pourquoi le modèle n'est-il pas dans la roue ? Comment le paquet le trouve-t-il ?

Le modèle `sentiment.joblib` n'est pas inclus dans la roue (`.whl`) car il peut être volumineux et doit pouvoir être réentraîné ou remplacé indépendamment du code. Cela permet de distribuer un paquet plus léger et plus facile à maintenir.

Le paquet retrouve le modèle grâce à la variable d'environnement `SENTIMENT_MODELE`, qui indique son emplacement. Si cette variable n'est pas définie, l'application utilise par défaut le chemin `models/sentiment.joblib` relatif à la racine du paquet.

## 2. Qu'est-ce qui a changé dans api/model.py quand predict() est entré dans le paquet, et pourquoi est-ce mieux ?

Nous avons déplacé `predict.py` du dossier `src/` vers le paquet `sentiment_app/`, en conservant un fichier de compatibilité dans `src/`.

Dans `api/model.py`, nous avons supprimé la modification manuelle de `sys.path` et remplacé les anciens imports par :

```python
from sentiment_app.predict import charger_modele
from sentiment_app.predict import predict as _predict
```

Cette modification rend le code plus propre, maintenable et portable. L'API peut désormais importer directement le module installé, sans dépendre de l'organisation locale des dossiers.

Après cette modification, les tests ont réussi avec **104 passed, 1 xfailed et aucun failed**.

## 3. La roue installée hors du dépôt : qu'a-t-il fallu lui fournir, et pourquoi scikit-learn est-il épinglé dans pyproject.toml ?

La roue contient le code de l'application, mais pas le modèle entraîné. Pour utiliser la prédiction depuis un environnement externe, il faut donc lui fournir le chemin du fichier `sentiment.joblib` grâce à la variable `SENTIMENT_MODELE`.

La version de `scikit-learn` est limitée à `>=1.5,<1.6` dans `pyproject.toml` pour garantir la compatibilité avec le modèle sauvegardé. En effet, un modèle entraîné avec une version différente peut provoquer des erreurs lors du chargement, notamment une erreur `AttributeError` liée à `LogisticRegression`.

Cette contrainte assure une meilleure reproductibilité et évite les incompatibilités entre l'environnement d'entraînement et celui d'exécution.