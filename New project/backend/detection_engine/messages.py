import re

from .models import Assessment, Evidence
from .urls import analyze_url, build_assessment

PATTERNS = [
    ("urgency", r"\b(urgent|immediately|act now|within \d+ hours?|account.{0,20}(suspend|locked|closed))\b", "Creates pressure to act quickly", "Scammers often rush people so they have less time to check whether a request is real.", "medium"),
    ("credential_request", r"\b(password|passcode|one.time code|verification code|login details|sign in to verify)\b", "Asks for sign-in details or a code", "A request for a password or one-time code can let someone take over an account. Legitimate support staff should not ask you to share these codes in a message.", "high"),
    ("payment_request", r"\b(gift cards?|crypto(currency)?|wire transfer|pay (a )?(fee|fine|tax)|payment required|send money)\b", "Requests an unusual payment", "Gift cards, cryptocurrency, or an unexpected transfer are difficult to reverse and are common scam payment methods.", "high"),
    ("prize_claim", r"\b(you('ve| have) won|claim your prize|free prize|selected as a winner|lottery)\b", "Promises a prize or unexpected reward", "Unexpected prizes are often used to collect personal details or persuade people to pay a made-up fee.", "medium"),
    ("impersonation", r"\b(CEO|boss|police|tax office|revenue agency|bank security|support team)\b", "Claims to be an authority or trusted organization", "A familiar organization name alone does not confirm who sent the message. Verify through a phone number or website you find independently.", "low"),
]


def analyze_message(message: str) -> Assessment:
    evidence: list[Evidence] = []
    for code, pattern, title, explanation, severity in PATTERNS:
        if re.search(pattern, message, flags=re.IGNORECASE):
            evidence.append(Evidence(code, title, explanation, severity))
    urls = re.findall(r"(?i)(?:https?://|www\.)[^\s<>\]\[()]+", message)
    checked_urls = 0
    for raw_url in urls[:5]:
        candidate = raw_url.rstrip(".,!?;:")
        if candidate.lower().startswith("www."):
            candidate = "https://" + candidate
        try:
            result = analyze_url(candidate)
        except ValueError:
            continue
        checked_urls += 1
        for item in result.evidence:
            if item.code not in {entry.code for entry in evidence}:
                evidence.append(item)
    checks = ["Checked wording for urgency, payment, credential, prize and impersonation patterns"]
    if urls:
        checks.append(f"Found {len(urls)} link(s); locally inspected {checked_urls} of the first five")
    return build_assessment("message", evidence, tuple(checks), ("Message text was analyzed locally and not saved.", "Patterns can miss new scams or flag legitimate messages.", "Links were not opened or checked against live threat lists."), "No obvious warning signs were found in this message.")
