from dataclasses import dataclass, field
from typing import List

@dataclass
class Config:
    hashtags: List[str] = field(default_factory=lambda: ["#nifty50", "#sensex", "#intraday", "#banknifty"])
    hours: int = 24
    min_tweets: int = 2000
    raw_out: str = "data/raw/tweets.parquet"
    processed_out: str = "data/processed/tweets_clean.parquet"
    features_out: str = "data/features/features.parquet"
    signals_out: str = "data/signals/signals.parquet"
    max_per_hashtag: int = 5000
    timezone: str = "Asia/Kolkata"
