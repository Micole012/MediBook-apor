import os
from flask import Flask, render_template

def create_app():
    app = Flask(__name__, template_folder='templates', static_folder='static')

    @app.route('/')
    def home():
        return render_template('ss.html')

    @app.route('/health')
    def health():
        return {'status': 'ok'}

    return app

if __name__ == '__main__':
    app = create_app()
    debug = os.environ.get('FLASK_DEBUG', '0') == '1'
    host = os.environ.get('FLASK_HOST', '127.0.0.1')
    port = int(os.environ.get('FLASK_PORT', '5000'))
    app.run(host=host, port=port, debug=debug)