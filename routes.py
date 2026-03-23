from flask import Blueprint, request, jsonify
from models import Article
from database import db

articles_bp = Blueprint('articles', __name__)

@articles_bp.route('/api/articles', methods=['POST'])
def creer_article():
    data = request.get_json()
    if not data or not data.get('titre') or not data.get('auteur'):
        return jsonify({'erreur': 'titre et auteur sont obligatoires'}), 400
    article = Article(
        titre     = data['titre'],
        contenu   = data.get('contenu', ''),
        auteur    = data['auteur'],
        categorie = data.get('categorie', ''),
        tags      = data.get('tags', '')
    )
    db.session.add(article)
    db.session.commit()
    return jsonify({'message': 'Article créé', 'id': article.id}), 201

@articles_bp.route('/api/articles', methods=['GET'])
def lire_articles():
    categorie = request.args.get('categorie')
    auteur    = request.args.get('auteur')
    query = Article.query
    if categorie:
        query = query.filter_by(categorie=categorie)
    if auteur:
        query = query.filter_by(auteur=auteur)
    articles = query.all()
    return jsonify({'articles': [a.to_dict() for a in articles]}), 200

@articles_bp.route('/api/articles/<int:id>', methods=['GET'])
def lire_article(id):
    article = Article.query.get(id)
    if not article:
        return jsonify({'erreur': 'Article non trouvé'}), 404
    return jsonify(article.to_dict()), 200

@articles_bp.route('/api/articles/<int:id>', methods=['PUT'])
def modifier_article(id):
    article = Article.query.get(id)
    if not article:
        return jsonify({'erreur': 'Article non trouvé'}), 404
    data = request.get_json()
    article.titre     = data.get('titre', article.titre)
    article.contenu   = data.get('contenu', article.contenu)
    article.categorie = data.get('categorie', article.categorie)
    article.tags      = data.get('tags', article.tags)
    db.session.commit()
    return jsonify({'message': 'Article modifié'}), 200

@articles_bp.route('/api/articles/<int:id>', methods=['DELETE'])
def supprimer_article(id):
    article = Article.query.get(id)
    if not article:
        return jsonify({'erreur': 'Article non trouvé'}), 404
    db.session.delete(article)
    db.session.commit()
    return jsonify({'message': 'Article supprimé'}), 200

@articles_bp.route('/api/articles/search', methods=['GET'])
def rechercher_articles():
    texte = request.args.get('query', '')
    if not texte:
        return jsonify({'erreur': 'Paramètre query manquant'}), 400
    articles = Article.query.filter(
        Article.titre.contains(texte) | Article.contenu.contains(texte)
    ).all()
    return jsonify({'articles': [a.to_dict() for a in articles]}), 200
