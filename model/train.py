sample_urls = [
    ("http://paypal-login.verify-account.com/signin", "phishing"),
    ("https://www.google.com", "legitimate"),
    ("http://192.168.1.1/bank/login", "phishing"),
    ("https://github.com/user/repo", "legitimate"),
]
print("Sample dataset loaded.")
for url, label in sample_urls:
    print(f"  [{label.upper()}] {url}")
print("Model training simulation complete.")
# Model v1.0 - accuracy benchmark by Dev3
