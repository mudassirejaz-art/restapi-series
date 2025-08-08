# app/__init__.py
from flask import Flask
from app.routes.scraping import scraping_bp  # Example scraping blueprint

def create_app(config_class):
    app = Flask(__name__)
    app.config.from_object(config_class)  # <-- This is essential

    from app.routes.scraping import scraping_bp
    app.register_blueprint(scraping_bp, url_prefix='/scrape')

    return app
