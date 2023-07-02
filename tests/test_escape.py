from src.regex_tutor import escape_literal

def test_escape_literal_simple():
    assert escape_literal("a.b") == "a\\.b"
