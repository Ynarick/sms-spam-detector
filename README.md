# Détecteur de spam SMS

Classe un SMS en anglais comme `spam` ou `ham` (message normal).

![Pipeline](docs/pipeline.png)

## Lancer
    pip install -r requirements.txt
    python train.py
    uvicorn api.main:app --reload

Documentation interactive : http://127.0.0.1:8000/docs

## API
- `GET /health`
- `POST /predict` avec `{"text": "Win a free prize now"}`

## Déploiement
- API (Render, Web Service Python) : build `pip install -r requirements.txt`, start `uvicorn api.main:app --host 0.0.0.0 --port $PORT`
- Interface : contenu de `space/` dans un Static Space Hugging Face

## Résultats
Voir `model/metrics.json`.

## Limites
Données anciennes et en anglais : le modèle ne détecte pas de façon fiable les arnaques en français ou en malgache.

## Données
SMS Spam Collection (Almeida et Hidalgo), UCI Machine Learning Repository, licence CC BY 4.0.

## Membres du groupe
- ANDRIANARIVO Yves Narindra Erick : mise en place et déploiement
- RAZAFIMAHARAVO Tantelinirina : tests
- ANDRIAHARILALA Solofoniaina Arno : explication du pipeline
- RANDRIANARIJAONA Mamonjihajaina Miandry : interface
- RAMANANTSITOHAINA Mahefa Fiderana : API
- RAHERIMALALA Rinasoa Michèle : résultats
