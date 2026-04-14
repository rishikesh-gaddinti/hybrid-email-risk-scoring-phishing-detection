import re
import urllib.parse
import pandas as pd
import numpy as np

# Feature Extractors

def extract_email_features(text):
    text = str(text)
    
    # Keyword Lists
    urgency_words = ['urgent', 'verify', 'update', 'login', 'suspend', 'immediate']
    suspicious_keywords = ['click here', 'claim', 'prize', 'limited time', 'winner']
    sender_words = ['bank', 'paypal', 'account', 'support', 'security']

    lower_text = text.lower()
    
    # 1. Message Length
    msg_length = len(text)
    
    # 2. Capital letter ratio
    caps_count = sum(1 for c in text if c.isupper())
    caps_ratio = caps_count / msg_length if msg_length > 0 else 0
    
    # 3. Special characters count (e.g. !, $, *, ?)
    special_chars = sum(1 for c in text if c in "!$*?")
    
    # 4. Presence of links (http or https)
    has_links = 1 if 'http' in lower_text or 'www' in lower_text else 0
    
    # 5. Urgency words count
    urgency_count = sum(1 for word in urgency_words if word in lower_text)
    
    # 6. Suspicious keywords count
    suspicious_count = sum(1 for word in suspicious_keywords if word in lower_text)
    
    # 7. Sender-like words count
    sender_count = sum(1 for word in sender_words if word in lower_text)
    
    return {
        'msg_length': msg_length,
        'caps_ratio': caps_ratio,
        'special_chars': special_chars,
        'has_links': has_links,
        'urgency_count': urgency_count,
        'suspicious_count': suspicious_count,
        'sender_count': sender_count
    }

def extract_url_features(url):
    url = str(url)
    lower_url = url.lower()
    
    # 1. URL length
    url_length = len(url)
    
    # 2. HTTPS usage
    uses_https = 1 if url.startswith('https') else 0
    
    # 3. Presence of @ symbol
    has_at_symbol = 1 if '@' in url else 0
    
    # 4. Number of dots (often subdomains or IP addresses)
    num_dots = url.count('.')
    
    parsed = urllib.parse.urlparse(url)
    domain = parsed.netloc
    path = parsed.path
    
    # 5. Hyphen in domain
    hyphen_in_domain = 1 if '-' in domain else 0
    
    # 6. Suspicious keywords in URL
    suspicious_keywords = ['login', 'verify', 'update', 'secure', 'account', 'banking', 'free', 'prize']
    suspicious_in_url = sum(1 for word in suspicious_keywords if word in lower_url)
    
    # 7. Numeric characters
    num_digits = sum(1 for c in url if c.isdigit())
    
    # 8. Subdomain count (naively checking dots in domain minus 1 for the tld)
    subdomain_count = max(0, domain.count('.') - 1)
    
    return {
        'url_length': url_length,
        'uses_https': uses_https,
        'has_at_symbol': has_at_symbol,
        'num_dots': num_dots,
        'hyphen_in_domain': hyphen_in_domain,
        'suspicious_in_url': suspicious_in_url,
        'num_digits': num_digits,
        'subdomain_count': subdomain_count
    }

def get_email_feature_matrix(texts):
    features = [extract_email_features(t) for t in texts]
    return pd.DataFrame(features)

def get_url_feature_matrix(urls):
    features = [extract_url_features(u) for u in urls]
    return pd.DataFrame(features)

class PhishingDetector:
    def __init__(self, email_model=None, url_model=None):
        self.email_model = email_model
        self.url_model = url_model
        
    def predict_email(self, text):
        features = get_email_feature_matrix([text])
        prob = self.email_model.predict_proba(features)[0][1] # Probability of phishing (class 1)
        pred = 1 if prob > 0.5 else 0
        return pred, prob
        
    def predict_url(self, url):
        features = get_url_feature_matrix([url])
        prob = self.url_model.predict_proba(features)[0][1]
        pred = 1 if prob > 0.5 else 0
        return pred, prob
        
    def calculate_risk_score(self, email_prob, url_prob):
        # Hybrid Risk Scoring Engine
        # Weighting: e.g. 60% URL, 40% Email if both are present
        if email_prob is not None and url_prob is not None:
            combined_prob = (0.6 * url_prob) + (0.4 * email_prob)
        elif email_prob is not None:
            combined_prob = email_prob
        elif url_prob is not None:
            combined_prob = url_prob
        else:
            combined_prob = 0.0
            
        risk_score = combined_prob * 100
        
        # Confidence logic
        if risk_score > 75:
            confidence = "High"
            status = "Phishing Detected"
        elif risk_score > 40:
            confidence = "Medium"
            status = "Suspicious"
        else:
            confidence = "Low"
            status = "Safe"
            
        return risk_score, confidence, status
