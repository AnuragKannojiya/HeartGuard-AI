from app.core.safety import detect_emergency_terms


def test_detects_emergency_terms():
    matches = detect_emergency_terms("I have chest pain and shortness of breath")
    assert "chest pain" in matches
    assert "shortness of breath" in matches
