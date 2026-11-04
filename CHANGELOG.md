# Journal des versions

Le numéro de version suit les TP : 0.N.0 à la fin du TP N. Chaque version publiée porte une étiquette Git `v0.N.0`.

## 0.6.0 (TP6) : le paquet

- Pour l'utilisateur : l'application peut désormais être distribuée sous forme d'un paquet Python installable (.whl) avec pip. Une commande sentiment permet d'afficher la version, d'effectuer des prédictions, de lancer l'API FastAPI et l'interface Streamlit.

Pour le développeur : le module predict.py a été déplacé dans sentiment_app/. Les imports de l'API ont été simplifiés, sans modification de sys.path. Le chemin du modèle est maintenant configurable grâce à la variable d'environnement SENTIMENT_MODELE.

Pour la CI : le pipeline est configuré pour construire une roue, l'installer dans un environnement indépendant et vérifier son fonctionnement. La version de scikit-learn est épinglée pour garantir la compatibilité avec le modèle entraîné.

Qualité : les tests réalisés après la migration du module ont donné 104 tests réussis, 1 échec attendu (xfailed) et aucun échec inattendu.

Version : passage à 0.6.0, avec une configuration centralisée dans pyproject.toml et une étiquette Git v0.6.0 prévue pour la publication.

## 0.5.0 (TP5) : l'interface

- Page Streamlit : un avis, ou un fichier d'avis ; le client HTTP traduit chaque réponse de l'API.

## 0.4.0 (TP4) : tests et qualité

- Contrat d'entrée testé, abstention `INDETERMINE`, jeu d'or, tests d'intégration, contrat typé, ruff, mypy, pre-commit.

## 0.3.0 (TP3) : l'API

- FastAPI : `/health`, `/predict`, contrat Pydantic ; la CI entraîne le modèle avant les tests.

## 0.2.0 (TP2) : le modèle

- TF-IDF et régression logistique ; les métriques sont versionnées, le modèle ne l'est pas.

## 0.1.0 (TP1) : le cadrage

- Environnement Python 3.11, structure du dépôt, trois fiches de cadrage, dépôt GitHub à deux auteurs.
