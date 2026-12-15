from __future__ import annotations

import ipaddress
import re
import unicodedata
from urllib.parse import parse_qsl, urlsplit

from .models import Assessment, Evidence

SHORTENERS = {"bit.ly", "t.co", "tinyurl.com", "ow.ly", "is.gd", "buff.ly"}
BRANDS = ("paypal", "amazon", "apple", "microsoft", "google", "netflix", "bank", "dhl")
SUSPICIOUS_PARAMS = {"redirect", "redirect_uri", "return", "returnurl", "continue", "next", "url", "target"}


def normalize_url(raw: str) -> str:
    value = raw.strip()
    if not value:
        raise ValueError("Enter a website address to check.")
    if any(ord(char) < 32 for char in value) or "\\" in value:
        raise ValueError("This address contains characters that cannot be checked safely.")
    if not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*://", value):
        value = "https://" + value
    parts = urlsplit(value)
    if parts.scheme.lower() not in {"http", "https"} or not parts.hostname:
        raise ValueError("Enter a valid web address beginning with a domain name.")
    if parts.username or parts.password:
        raise ValueError("Addresses containing sign-in details cannot be checked.")
    try:
        port = parts.port
    except ValueError as exc:
        raise ValueError("This address has an invalid port number.") from exc
    host = parts.hostname.rstrip(".").lower()
    if "%" in host:
        raise ValueError("This address contains an encoded website name that cannot be checked reliably.")
    try:
        host = host.encode("idna").decode("ascii")
    except UnicodeError as exc:
        raise ValueError("This domain name could not be read safely.") from exc
    netloc = f"[{host}]" if ":" in host else host
    if port is not None:
        netloc += f":{port}"
    return parts._replace(scheme=parts.scheme.lower(), netloc=netloc).geturl()


def analyze_url(raw: str) -> Assessment:
    normalized = normalize_url(raw)
    parts = urlsplit(normalized)
    host = parts.hostname or ""
    evidence: list[Evidence] = []

    try:
        address = ipaddress.ip_address(host.strip("[]"))
    except ValueError:
        address = None
    if address:
        evidence.append(Evidence("ip_host", "Uses a numeric address", "This link goes directly to a numeric network address instead of a familiar website name, which is unusual for a consumer sign-in or payment page.", "high"))
    if host in SHORTENERS:
        evidence.append(Evidence("shortened_link", "Hides its destination", "A link-shortening service can conceal the website you will reach until after you open it.", "medium"))
    if host.startswith("xn--") or any(label.startswith("xn--") for label in host.split(".")):
        evidence.append(Evidence("internationalized_domain", "Uses an encoded domain name", "Some international characters can resemble familiar letters. This encoding alone does not prove fraud, but it makes the visible name harder to judge.", "medium"))
    labels = host.split(".")
    if len(labels) > 4 or len(host) > 60:
        evidence.append(Evidence("complex_host", "Has an unusually long website name", "Long or deeply nested website names can make it harder to see who controls the site.", "low"))
    if any(brand in host and not host == brand + ".com" and not host.endswith("." + brand + ".com") for brand in BRANDS):
        evidence.append(Evidence("brand_in_domain", "Mentions a familiar brand in the address", "A brand name appearing inside a different website address may be an attempt to look official. Check the actual ending of the domain.", "medium"))
    if parts.scheme == "http":
        evidence.append(Evidence("unencrypted_http", "Does not use a secure web connection", "The address starts with HTTP rather than HTTPS. This does not establish that the site is a scam, but information sent to it may not be protected in transit.", "low"))
    if parts.port and parts.port not in {80, 443}:
        evidence.append(Evidence("unusual_port", "Uses an uncommon connection setting", "The link specifies a nonstandard port, which is uncommon for ordinary shopping or account pages.", "low"))
    if re.search(r"%[0-9a-fA-F]{2}", parts.path + parts.query):
        evidence.append(Evidence("encoded_url", "Contains encoded parts", "Some of the address is written in an encoded form that can hide its meaning. Encoded text can be legitimate, but deserves care when paired with other warning signs.", "low"))
    if any(key.lower() in SUSPICIOUS_PARAMS for key, _ in parse_qsl(parts.query, keep_blank_values=True)):
        evidence.append(Evidence("redirect_parameter", "May pass you to another page", "The address includes a parameter commonly used to redirect visitors. Its final destination cannot be confirmed without opening the link, which SafeCircle never does.", "medium"))
    return build_assessment("website", evidence, ("Parsed and normalized the address", "Checked domain shape, encoding, ports and redirect-style parameters"),
                            ("SafeCircle did not open this link, look up its domain, or check live threat lists.", "This is a rule-based check; a website with no warnings is not guaranteed safe."),
                            "This link has warning signs to review." if evidence else "No obvious warning signs were found in this address.")


def build_assessment(kind: str, evidence: list[Evidence], checks: tuple[str, ...], limits: tuple[str, ...], clean_summary: str) -> Assessment:
    if any(item.severity == "high" for item in evidence):
        outcome = "danger"
        headline = "Potential danger detected"
        summary = "This has warning signs that could be used to mislead you. Avoid signing in, sharing personal details, or making a payment through it."
        steps = ("Do not open the link or share personal or payment details.", "If this claims to be from a company, visit its official website using a saved bookmark or typed address.")
    elif evidence:
        outcome = "caution"
        headline = "Take a closer look"
        summary = clean_summary
        steps = ("Pause before opening or entering any information.", "Contact the person or company through a channel you already trust.")
    else:
        outcome = "clear"
        headline = "No obvious warning signs"
        summary = clean_summary
        steps = ("Only continue if you expected this link and trust who sent it.", "Never share one-time codes or passwords through a link in a message.")
    return Assessment(outcome, headline, summary, tuple(evidence), steps, checks, limits, kind)
