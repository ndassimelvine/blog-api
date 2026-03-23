```
# Blog API

API REST pour gérer des articles de blog.

## Installation

python3 -m venv venv
source venv/bin/activate
pip install flask flask-sqlalchemy flasgger

## Lancer le serveur

python3 app.py

## Endpoints

- POST   /api/articles              -> Créer un article
- GET    /api/articles              -> Lister les articles
- GET    /api/articles/{id}         -> Lire un article
- PUT    /api/articles/{id}         -> Modifier un article
- DELETE /api/articles/{id}         -> Supprimer un article
- GET    /api/articles/search?query -> Rechercher un article

## Exemple de données

{
    "titre": "Mon premier article",
    "contenu": "Contenu de l'article",
    "auteur": "Melvine",
    "categorie": "Technologie",
    "tags": "python, flask, api"
}
