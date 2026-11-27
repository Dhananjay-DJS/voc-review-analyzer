import json
from src.analyzer import ReviewAnalyzer


def main():
    analyzer = ReviewAnalyzer.from_csv("data/sample_reviews.csv")
    report = analyzer.generate_report()

    print("=== Voice of Customer (VoC) Insights Report ===")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()