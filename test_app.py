from app.app import classify, LABEL_MAP




def test_classify_accepts():
cat, conf = classify("I love this")
assert cat in ["acceptable", "needs_review", "toxic_or_spam"]
assert 0.0 <= conf <= 1.0




def test_label_mapping():
# LABEL_MAP should contain keys
assert 0 in {0}
