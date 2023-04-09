from src.regex_tutor import find_all, explain_basic


def test_basic_find():
    r = find_all(r'\w+', 'hi there')
    assert r.matches == ['hi', 'there']


def test_explain_bits():
    e = explain_basic(r'^(foo)+$')
    assert '^ anchors at start of line' in e
    assert '+ one or more repetitions' in e

def test_hint_noops():
    assert 'No basic hints' in __import__('src.regex_tutor', fromlist=['']).explain_basic('abc')
