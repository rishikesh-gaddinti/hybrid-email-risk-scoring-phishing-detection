import pandas as pd
import random
import os

# Create data directory if it doesn't exist
os.makedirs('data', exist_ok=True)

# Generate Synthetic Emails
def generate_phishing_email():
    urgency_words = ["urgent", "verify", "update", "login", "immediate action required", "suspend"]
    sender_words = ["bank", "paypal", "account", "support", "security", "administrator"]
    links = ["http://verify-your-account.com", "http://paypal-update.net", "http://login-secure-bank.com"]
    texts = [
        f"Dear customer, your {random.choice(sender_words)} needs an {random.choice(urgency_words)}. Please click the link: {random.choice(links)}",
        f"URGENT: {random.choice(sender_words)} alert! {random.choice(urgency_words)} your information immediately to avoid suspension. {random.choice(links)}",
        f"You have a message from {random.choice(sender_words)}. Please {random.choice(urgency_words)} now. {random.choice(links)}"
    ]
    return random.choice(texts)

def generate_safe_email():
    texts = [
        "Hi team, just wanted to check on the status of the project report. Let me know if you need help.",
        "Don't forget we have a meeting scheduled for 3 PM today. See you there.",
        "Mom, can you call me when you are free? Thanks.",
        "Attached is the invoice for last month's services. Let me know if you have questions."
    ]
    return random.choice(texts)

email_data = []
for _ in range(500):
    email_data.append([generate_phishing_email(), 1])
    email_data.append([generate_safe_email(), 0])

random.shuffle(email_data)
df_emails = pd.DataFrame(email_data, columns=['text', 'label'])
df_emails.to_csv('data/emails.csv', index=False)
print("Saved data/emails.csv with 1000 records.")

# Generate Synthetic URLs
def generate_phishing_url():
    domains = ["secure-login", "verify-account", "update-paypal", "banking-alert", "free-money"]
    tlds = [".com", ".net", ".org", ".xyz", ".info"]
    url = f"http://{random.choice(domains)}{random.randint(10,99)}{random.choice(tlds)}/login.php?id={random.randint(1000,9999)}"
    if random.random() > 0.5:
        url = url.replace("http", "https")
    if random.random() > 0.7:
        url += "@suspicious.domain.com"
    return url

def generate_safe_url():
    domains = ["google", "wikipedia", "amazon", "microsoft", "github"]
    tlds = [".com", ".org"]
    url = f"https://www.{random.choice(domains)}{random.choice(tlds)}"
    if random.random() > 0.5:
        url += "/docs/info"
    return url

url_data = []
for _ in range(500):
    url_data.append([generate_phishing_url(), 1])
    url_data.append([generate_safe_url(), 0])

random.shuffle(url_data)
df_urls = pd.DataFrame(url_data, columns=['url', 'label'])
df_urls.to_csv('data/urls.csv', index=False)
print("Saved data/urls.csv with 1000 records.")
