import re

PHISHING_KEYWORDS = ['login', 'verify', 'secure', 'account', 'update', 'banking', 'paypal', 'signin']

def extract_features(url):
    features = {
        'length': len(url),
        'has_ip': bool(re.search(r'\d+\.\d+\.\d+\.\d+', url)),
        'has_at': '@' in url,
        'has_double_slash': url.count('//') > 1,
        'keyword_count': sum(1 for kw in PHISHING_KEYWORDS if kw in url.lower()),
        'subdomain_count': url.replace('https://', '').replace('http://', '').split('/')[0].count('.'),
    }
    return features

def predict_url(url):
    features = extract_features(url)
    score = 0
    if features['length'] > 75: score += 2
    if features['has_ip']: score += 3
    if features['has_at']: score += 3
    if features['has_double_slash']: score += 2
    if features['keyword_count'] >= 2: score += 2
    if features['subdomain_count'] >= 3: score += 2
    return 'phishing' if score >= 5 else 'legitimate'
# Extended keyword list - Dev4
