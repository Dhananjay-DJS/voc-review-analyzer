import csv
import re
from collections import Counter
from typing import List, Dict, Any


class ReviewAnalyzer:
    """
    Analyzes customer feedback to extract sentiment distribution,
    recurring pain points, and actionable Voice-of-Customer (VoC) metrics.
    """

    STOPWORDS = {
        "the", "and", "is", "to", "of", "a", "in", "for", "on", "with",
        "was", "are", "this", "that", "it", "as", "at", "be", "or", "from",
        "very", "our", "after", "until", "during", "though"
    }

    POSITIVE_WORDS = {
        "great", "fast", "clean", "responsive", "good", "easy",
        "love", "smooth", "best", "solid", "reliable", "helpful"
    }

    NEGATIVE_WORDS = {
        "crashes", "slow", "terrible", "bug", "waste", "confusing",
        "broken", "issue", "never", "frequently", "high"
    }

    def __init__(self, reviews: List[Dict[str, Any]]):
        self.reviews = reviews

    @classmethod
    def from_csv(cls, filepath: str) -> "ReviewAnalyzer":
        """Factory method to load reviews directly from a CSV file."""
        reviews = []
        with open(filepath, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                row["rating"] = int(row["rating"])
                reviews.append(row)
        return cls(reviews)

    def _tokenize(self, text: str) -> List[str]:
        """Normalizes text and removes punctuation and common stopwords."""
        words = re.findall(r"\b[a-z]{3,}\b", text.lower())
        return [w for w in words if w not in self.STOPWORDS]

    def classify_sentiment(self, text: str, rating: int) -> str:
        """
        Combines lexicon keyword scoring with numeric rating
        to classify a review as Positive, Neutral, or Negative.
        """
        tokens = set(self._tokenize(text))
        pos_hits = len(tokens & self.POSITIVE_WORDS)
        neg_hits = len(tokens & self.NEGATIVE_WORDS)

        if rating >= 4 and pos_hits >= neg_hits:
            return "Positive"
        elif rating <= 2 or neg_hits > pos_hits:
            return "Negative"
        return "Neutral"

    def generate_report(self) -> Dict[str, Any]:
        """Generates aggregated VoC insights across all loaded reviews."""
        if not self.reviews:
            return {"error": "No reviews available for analysis."}

        sentiment_counts = Counter()
        negative_keywords = Counter()
        positive_keywords = Counter()
        total_rating = 0

        for item in self.reviews:
            rating = item["rating"]
            text = item["review_text"]
            total_rating += rating

            sentiment = self.classify_sentiment(text, rating)
            sentiment_counts[sentiment] += 1

            tokens = self._tokenize(text)
            if sentiment == "Negative":
                negative_keywords.update(tokens)
            elif sentiment == "Positive":
                positive_keywords.update(tokens)

        total = len(self.reviews)
        return {
            "total_reviews": total,
            "average_rating": round(total_rating / total, 2),
            "sentiment_breakdown": dict(sentiment_counts),
            "top_pain_points": negative_keywords.most_common(5),
            "top_strengths": positive_keywords.most_common(5),
        }