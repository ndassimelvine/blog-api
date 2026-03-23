from database import db
from datetime import datetime

class Article(db.Model):
    __tablename__ = 'articles'

    id        = db.Column(db.Integer, primary_key=True)
    titre     = db.Column(db.String(200), nullable=False)
    contenu   = db.Column(db.Text, nullable=False)
    auteur    = db.Column(db.String(100), nullable=False)
    date      = db.Column(db.DateTime, default=datetime.utcnow)
    categorie = db.Column(db.String(100))
    tags      = db.Column(db.String(200))

    def to_dict(self):
        return {
            'id':        self.id,
            'titre':     self.titre,
            'contenu':   self.contenu,
            'auteur':    self.auteur,
            'date':      self.date.strftime('%Y-%m-%d %H:%M:%S'),
            'categorie': self.categorie,
            'tags':      self.tags
        }
