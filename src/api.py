from typing import List
from fastapi import FastAPI
from pydantic import BaseModel
from src.analyzer import ReviewAnalyzer

app = FastAPI(title="VoC Review Insights API", version="1.0.0")


class ReviewItem(BaseModel):
    review_id: int
    product: str
    rating: int
    review_text: str


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/sample-report")
def get_sample_report():
    analyzer = ReviewAnalyzer.from_csv("data/sample_reviews.csv")
    return analyzer.generate_report()


@app.post("/analyze")
def analyze_reviews(reviews: List[ReviewItem]):
    raw_data = [r.model_dump() for r in reviews]
    analyzer = ReviewAnalyzer(raw_data)
    return analyzer.generate_report()