from flask import Flask
from database import init_db
from routes import articles_bp
from flasgger import Swagger

app = Flask(__name__)
Swagger(app)

init_db(app)
app.register_blueprint(articles_bp)

if __name__ == '__main__':
    app.run(debug=True)
