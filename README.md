# PhishGuard AI
An educational phishing-email screening application that uses machine learning to classify message text. It combines a TF-IDF vectorizer and logistic regression with transparent rule-based warnings.

## Features
- Paste email text or choose a fictional sample.
- View a phishing score and predicted class.
- Identify urgency, credential requests, financial requests and links.
- Get a reminder to independently verify the sender.
- Runs locally without an API key or cloud billing.

## Setup
Install Python 3.10+ and open a terminal in this folder.
```bash
python -m pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:8000 in your browser.
Run `python model.py` to reproduce the six-example evaluation.

## Technologies and workflow
Python, scikit-learn, TF-IDF (unigrams and bigrams), logistic regression, HTML/CSS, and the Python standard-library HTTP server.
Email input → TF-IDF features → logistic regression prediction → score and rule-based warning signs.

## Evaluation and limitations
36 fictional training examples (18 per class), six additional fictional evaluation examples. The model classified all six correctly. These deliberately simple examples are not representative of real email traffic. Scores are not calibrated probabilities of real-world compromise. Never use the prototype as the sole basis for trusting email. No remote fetching or message storage occurs.

## Future work
Evaluate on a larger labeled public dataset, detect obfuscated links and sender spoofing, and calibrate confidence scores.
