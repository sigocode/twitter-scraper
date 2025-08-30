from typing import List
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

# Define a stable columnar schema for parquet
SCHEMA = pa.schema([
    pa.field("tweet_id", pa.int64()),
    pa.field("username", pa.string()),
    pa.field("displayname", pa.string()),
    pa.field("timestamp", pa.timestamp("ms", tz="UTC")),
    pa.field("content", pa.string()),
    pa.field("like_count", pa.int64()),
    pa.field("retweet_count", pa.int64()),
    pa.field("reply_count", pa.int64()),
    pa.field("quote_count", pa.int64()),
    pa.field("language", pa.string()),
    pa.field("hashtags", pa.list_(pa.string())),
    pa.field("mentions", pa.list_(pa.string())),
    pa.field("source_hashtag", pa.string()),
])

ORDERED_COLUMNS: List[str] = [f.name for f in SCHEMA]

def to_table(df: pd.DataFrame) -> pa.Table:
    # Ensure all columns exist
    for col in ORDERED_COLUMNS:
        if col not in df.columns:
            if pa.types.is_list(SCHEMA.field(col).type):
                df[col] = [[] for _ in range(len(df))]
            else:
                df[col] = None

    # Convert timestamp to UTC datetime64[ms]
    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")

    table = pa.Table.from_pandas(
        df[ORDERED_COLUMNS],
        schema=SCHEMA,
        preserve_index=False
    )
    return table

def write_parquet(df: pd.DataFrame, path: str) -> None:
    table = to_table(df)
    pq.write_table(table, path, compression="snappy")
