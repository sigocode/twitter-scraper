
# Qode Tweet Intel — Real-time Market Intelligence (Assignment)

**Goal:** Collect, process, and analyze Indian stock market tweets (last 24h) without paid APIs, and convert text into quantitative trading signals with memory‑efficient plotting.

> Designed to satisfy the *"Technical Assignment - Software Developer Position"* from Qode Advisors LLP (data collection, processing, parquet storage, analysis, signals, performance, and documentation).

## Features
- **Scraping**: Uses `snscrape` (no paid APIs) to fetch tweets for: `#nifty50`, `#sensex`, `#intraday`, `#banknifty`.
- **Target**: 1000+ tweets from the **past 24 hours** (configurable).
- **Fields**: username, timestamp, content, engagement metrics (likes/retweets/replies), mentions, hashtags, language.
- **Engineering**: Deduplication, Unicode handling, cleaning & normalization.
- **Storage**: Columnar **Parquet** files using `pyarrow` with a defined schema.
- **Signals**: TF‑IDF + optional embeddings → composite signals with confidence intervals.
- **Performance**: Concurrent fetching across hashtags, chunked IO, streaming transforms.
- **Visualization**: Memory‑aware plotting with down-sampling.
- **Logging**: Structured logs with `rich`.
- **CLI**: `typer` commands for one‑shot runs and modular stages.

## Quick Start

```bash
# 1) Create & activate a virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2) Install deps
pip install -r requirements.txt

# 3) Run end-to-end pipeline (24h window, 2000+ tweets)
python -m qode_tweet_intel.main run --min-tweets 2000 --hours 24

# Or run stage-by-stage
python -m qode_tweet_intel.main scrape --hashtags "#nifty50,#sensex,#intraday,#banknifty" --hours 24 --out data/raw/tweets.parquet
python -m qode_tweet_intel.main process --inp data/raw/tweets.parquet --out data/processed/tweets_clean.parquet
python -m qode_tweet_intel.main features --inp data/processed/tweets_clean.parquet --out data/features/features.parquet
python -m qode_tweet_intel.main signals --inp data/features/features.parquet --out data/signals/signals.parquet
python -m qode_tweet_intel.main visualize --inp data/signals/signals.parquet
```

### Notes
- `snscrape` does not require Twitter API keys. It scrapes public results and is widely used for research.
- For environments behind blocks or heavy rate limiting, consider rotating user agents or using a proxy (hooks provided in `scrape.py`).
- If you cannot access Twitter from your network, you can still run the pipeline on a **dummy sample** (see `sample_output/sample_tweets.parquet`).

## Repo Layout
```
qode-tweet-intel/
├─ src/qode_tweet_intel/
│  ├─ main.py            # Typer CLI orchestrator
│  ├─ config.py          # Central config
│  ├─ scrape.py          # 24h scraping via snscrape, concurrent across hashtags
│  ├─ process.py         # cleaning, normalization, dedup, parquet writing
│  ├─ storage.py         # schema & parquet helpers
│  └─ utils/logging_config.py
├─ data/{{raw,processed,features,signals}}/
├─ sample_output/        # sample parquet included to demo analysis stages
├─ tests/test_pipeline.py
├─ requirements.txt
├─ README.md
└─ notebooks/            # optional EDA
```

## Signals (High Level)
- `sentiment_score`: From TF‑IDF weighted linear model (simple baseline).
- `engagement_score`: Normalized likes/retweets/replies (log1p & z‑score).
- `buzz_score`: Volume per minute per hashtag, smoothed.
- `composite_score`: Weighted sum with learnable weights.
- 95% **confidence intervals** via bootstrap over minute buckets.

## License
MIT for the assignment submission.
