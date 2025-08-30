import datetime as dt
from typing import List, Dict, Any
import pandas as pd
from concurrent.futures import ThreadPoolExecutor, as_completed
from .utils.logging_config import setup_logging

log = setup_logging()

def scrape(hashtags, hours=24, max_items=100):
    import datetime as dt
    import pandas as pd
    import snscrape.modules.twitter as sntwitter

    since_utc = dt.datetime.utcnow() - dt.timedelta(hours=hours)
    all_rows = []
    for tag in hashtags:
        query = f"{tag} since:{since_utc.strftime('%Y-%m-%d')}"
        print(f"Fetching {tag} ...")
        for i, item in enumerate(sntwitter.TwitterSearchScraper(query).get_items()):
            row = {
                "id": item.id,
                "date": item.date,
                "user": item.user.username,
                "content": item.rawContent,
                "likes": item.likeCount,
                "retweets": item.retweetCount,
                "replies": item.replyCount,
            }
            all_rows.append(row)
            if i + 1 >= max_items:
                break
    return pd.DataFrame(all_rows)
