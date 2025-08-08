# app/routes/scraping.py
import os, time
from urllib.parse import urlparse
from flask import Blueprint, jsonify, current_app
from app.utils.scraper import scrape_chapters  # or your chosen function
import json

scraping_bp = Blueprint('scraping', __name__, url_prefix='/scrape')

@scraping_bp.route('/chapters', methods=['GET'])
def get_chapters():
    target = current_app.config.get('TARGET_URL')
    if not target:
        return jsonify({'status': 'error', 'message': 'TARGET_URL not set'}), 400

    try:
        data = scrape_chapters(target)
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 502

    # Save JSON file automatically
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
    filename = f"scrape_{int(time.time())}.json"
    filepath = os.path.join(project_root, filename)

    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump({'status': 'success', 'data': data}, f, ensure_ascii=False, indent=2)

    return jsonify({'status': 'success', 'chapters': data, 'saved_file': filename}), 200
