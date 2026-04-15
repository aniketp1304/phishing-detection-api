# Phishing Detection API
A REST API that detects phishing URLs using heuristic analysis.

## Team Members
- Developer 1 (main branch)
- Developer 2 (feature/api)
- Developer 3 (feature/model)
- Developer 4 (feature/lib)

## Run Locally
pip install -r requirements.txt
python app/app.py

## Docker
docker build -t phishing-detection-api .
docker run -p 5000:5000 phishing-detection-api
