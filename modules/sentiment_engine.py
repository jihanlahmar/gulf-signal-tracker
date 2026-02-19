"""
Module 2: News Sentiment Engine for Morocco-Gulf Assets
Uses NewsAPI + VADER to score OCP, Tanger Med, TAQA, Eagle Hills news
"""
from newsapi import NewsApiClient
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import os

class SentimentEngine:
    def __init__(self):
        self.newsapi = NewsApiClient(api_key=os.getenv('NEWSAPI_KEY'))
        self.analyzer = SentimentIntensityAnalyzer()
    
    def fetch_news(self, query, days=7):
        """Fetch headlines for a keyword (OCP, Tanger Med, etc.)"""
        try:
            articles = self.newsapi.get_everything(
                q=query,
                language='en',
                sort_by='relevancy',
                page_size=5
            )
            headlines = [a['title'] for a in articles['articles'] if a['title']]
            return headlines
        except:
            return []
    
    def score_sentiment(self, headlines):
        """Score headlines with VADER: positive/negative/neutral"""
        if not headlines:
            return "Neutral", 0.0
        scores = [self.analyzer.polarity_scores(h)['compound'] for h in headlines]
        avg = sum(scores) / len(scores)
        if avg >= 0.05: return "Positive", avg
        if avg <= -0.05: return "Negative", avg
        return "Neutral", avg
    
    def get_asset_sentiment(self, asset_name, keywords):
        """Get sentiment for an asset using multiple keywords"""
        all_headlines = []
        for kw in keywords:
            headlines = self.fetch_news(kw)
            all_headlines.extend(headlines)
        sentiment, score = self.score_sentiment(all_headlines[:5])  # Top 5 only
        return sentiment, score, len(all_headlines)

# Pre-configured asset keywords for Morocco-Gulf focus
ASSET_KEYWORDS = {
    'OCP': ['OCP Morocco', 'phosphate Morocco', 'OCP green ammonia'],
    'Tanger Med': ['Tanger Med port', 'Tanger Med congestion', 'Morocco shipping'],
    'TAQA': ['TAQA Abu Dhabi', 'TAQA energy', 'UAE power demand'],
    'Eagle Hills': ['Eagle Hills Morocco', 'Eagle Hills Rabat', 'UAE real estate Morocco']
}
