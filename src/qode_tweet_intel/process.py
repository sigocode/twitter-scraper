import re
import pandas as pd
from .storage import write_parquet
from .utils.logging_config import setup_logging

log = setup_logging()

URL_RE = re.compile(r"https?://\S+")
SPACE_RE = re.compile(r"\s+")

def clean_text(s: str) -> str:
    if not isinstance(s, str):
        return ""
    s = s.replace("\u200d", "")  # zero-width joiner
    s = URL_RE.sub("", s)
    s = s.strip()
    s = SPACE_RE.sub(" ", s)
    return s

def normalize(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    if "content" in df.columns:
        df["content"] = df["content"].apply(clean_text)
    for col in ["username", "displayname", "language", "source_hashtag"]:
        if col in df.columns:
            df[col] = df[col].fillna("")
    if "tweet_id" in df.columns:
        before = len(df)
        df = df.drop_duplicates("tweet_id")
        log.info(f"dedup: {before - len(df)} duplicates removed")
    return df

def run(df_raw: pd.DataFrame, out_path: str) -> pd.DataFrame:
    df = normalize(df_raw)
    write_parquet(df, out_path)
    log.info(f"processed parquet -> {out_path}")
    return df
