import logging
from flask import Flask, request, jsonify
from lib.predictor import predict_url

logging.basicConfig(level=logging.INFO)
app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    url = data.get('url', '')
    if not url:
        return jsonify({'error': 'No URL provided'}), 400
    result = predict_url(url)
    logging.info(f"URL: {url} => {result}")
    return jsonify({'url': url, 'prediction': result})

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
# API module - enhanced by Dev2
