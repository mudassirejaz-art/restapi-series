# run.py

import os
from app import create_app
from app.config import config_map

config_name = os.getenv('FLASK_ENV', 'development')
app = create_app(config_map.get(config_name))
print(app.url_map)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)