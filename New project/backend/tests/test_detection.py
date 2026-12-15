import pytest

from backend.detection_engine.messages import analyze_message
from backend.detection_engine.urls import analyze_url, normalize_url


def test_normalizes_bare_domain_without_visiting_it():
    assert normalize_url(" Example.com/path ") == "https://example.com/path"


@pytest.mark.parametrize("raw", ["", "javascript:alert(1)", "https://user:pass@example.com", "https://example.com:bad/"])
def test_rejects_unsafe_or_invalid_url_forms(raw):
    with pytest.raises(ValueError):
        normalize_url(raw)


def test_detects_numeric_host_with_explanation():
    result = analyze_url("http://192.0.2.4/login")
    assert result.outcome == "danger"
    assert any(e.code == "ip_host" and e.explanation for e in result.evidence)


def test_neutral_result_is_not_a_safety_guarantee():
    result = analyze_url("https://example.com")
    assert result.outcome == "clear"
    assert "not guaranteed safe" in result.limitations[1]


def test_message_flags_payment_and_credential_requests():
    result = analyze_message("Urgent: verify your password now or pay the fee with gift cards.")
    codes = {item.code for item in result.evidence}
    assert result.outcome == "danger"
    assert {"urgency", "credential_request", "payment_request"} <= codes


def test_message_inspects_embedded_link_locally():
    result = analyze_message("Please check http://192.0.2.8/login")
    assert "ip_host" in {item.code for item in result.evidence}
