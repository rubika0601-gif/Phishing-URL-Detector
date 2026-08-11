from urllib.parse import urlparse

print("=" * 50)
print("        PHISHING URL DETECTOR")
print("=" * 50)

url = input("Enter URL: ")

parsed = urlparse(url)

score = 0
reasons = []

if parsed.scheme != "https":
    score += 1
    reasons.append("URL does not use HTTPS")

if "@" in url:
    score += 1
    reasons.append("URL contains @ symbol")

suspicious_words = [
    "login", "verify", "update",
    "secure", "bank", "account"
]

for word in suspicious_words:
    if word in url.lower():
        score += 1
        reasons.append("Contains suspicious word: " + word)
        break

if len(url) > 75:
    score += 1
    reasons.append("URL is unusually long")

print("\nResult:")

if score >= 2:
    print("SUSPICIOUS / POSSIBLE PHISHING URL")
else:
    print("URL APPEARS SAFE")

print("\nRisk Score:", score)

if reasons:
    print("\nReasons:")
    for reason in reasons:
        print("-", reason)

print("\nScan completed.")