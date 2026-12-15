from flask import Flask, request, jsonify, redirect
import string
import random

app = Flask(__name__)

url_database = {}

@app.route('/')
def home():
    return "Welcome to Simple URL Shortener API!"

@app.route('/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json(silent=True) or {}
    original_url = data.get('url')

    if not original_url:
        return jsonify({"error": "URL is required"}), 400

    if not original_url.startswith(("http://", "https://")):
        return jsonify({"error": "Invalid URL"}), 400

    short_code = ''.join(
        random.choices(string.ascii_letters + string.digits, k=6)
    )

    url_database[short_code] = original_url

    return jsonify({
        "original_url": original_url,
        "short_url": "/" + short_code
    }), 201

@app.route('/<short_code>')
def redirect_url(short_code):
    original_url = url_database.get(short_code)

    if original_url:
        return redirect(original_url)

    return jsonify({"error": "URL not found"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
    
