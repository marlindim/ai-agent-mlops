import unittest
from app import predict, TextIn

class TestModeration(unittest.TestCase):

    def test_toxic_text(self):
        """Should classify toxic language correctly"""
        payload = TextIn(text="You are an idiot")
        result = predict(payload)
        self.assertEqual(result["category"], "toxic")
        self.assertGreaterEqual(result["confidence"], 0.9)

    def test_spam_text(self):
        """Should classify spam or promotional messages"""
        payload = TextIn(text="Buy now at http://example.com")
        result = predict(payload)
        self.assertEqual(result["category"], "needs_review")
        self.assertGreaterEqual(result["confidence"], 0.8)

    def test_questionable_text(self):
        """Should classify uncertain/questionable content"""
        payload = TextIn(text="This might be questionable")
        result = predict(payload)
        self.assertEqual(result["category"], "needs_review")
        self.assertGreaterEqual(result["confidence"], 0.7)

    def test_borderline_text(self):
        """Should classify borderline words"""
        payload = TextIn(text="That was a dumb thing to do")
        result = predict(payload)
        self.assertEqual(result["category"], "needs_review")
        self.assertGreaterEqual(result["confidence"], 0.7)

    def test_clean_text(self):
        """Should classify acceptable/clean text"""
        payload = TextIn(text="I really like this project")
        result = predict(payload)
        self.assertEqual(result["category"], "acceptable")
        self.assertGreaterEqual(result["confidence"], 0.7)

    def test_empty_text(self):
        """Should raise HTTPException when text is missing"""
        with self.assertRaises(Exception):
            payload = TextIn(text=None)
            predict(payload)

if __name__ == "__main__":
    unittest.main()
