import re

def analyze_email(email_text):
    score = 0
    reasons = []

    urgent_keywords = [
        "urgent", "immediately", "asap", "act now",
        "verify now", "limited time", "account suspended"
    ]

    sensitive_keywords = [
        "password", "credit card", "bank account",
        "otp", "pin", "ssn", "social security"
    ]

    # Check for urgent language
    for word in urgent_keywords:
        if word.lower() in email_text.lower():
            score += 1
            reasons.append(f"Urgent phrase detected: '{word}'")

    # Check for sensitive information requests
    for word in sensitive_keywords:
        if word.lower() in email_text.lower():
            score += 2
            reasons.append(f"Sensitive information request: '{word}'")

    # Check for links
    links = re.findall(r'https?://\S+|www\.\S+', email_text)
    if links:
        score += len(links)
        reasons.append(f"Link(s) detected: {', '.join(links)}")

    # Classification
    if score >= 5:
        status = "High Risk"
    elif score >= 3:
        status = "Suspicious"
    else:
        status = "Safe"

    return status, reasons


email = input("Paste the email content:\n")

status, reasons = analyze_email(email)

print("\nEmail Status:", status)

if reasons:
    print("\nReasons:")
    for reason in reasons:
        print("-", reason)
