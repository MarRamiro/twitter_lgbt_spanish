"""
Step 2. Clean the text of the tweets before they are scored.

Input:  data/private/raw_main.csv and data/private/raw_benchmark.csv
Output: data/private/cleaned_main.csv and data/private/cleaned_benchmark.csv
"""
import re
from pathlib import Path

import pandas as pd

PRIVATE_DIR = Path(__file__).resolve().parent.parent / "data" / "private"

# Columns kept in the datasets. Names, usernames and links to the authors are not kept.
COLUMNS = [
    "id", "createdAt", "source", "lang", "retweetCount", "replyCount", "likeCount",
    "quoteCount", "viewCount", "bookmarkCount", "isReply", "conversationId",
    "author_verified", "author_blue_verified", "author_followers", "author_following",
    "author_tweets", "author_createdAt", "hashtags", "author_isAutomated",
    "author_fastFollowersCount", "author_favouritesCount",
]


def clean_text(text):
    """Remove mentions, URLs and the # symbol. The word of each hashtag is kept."""
    text = re.sub(r"@[A-Za-z0-9_]+", "", text)
    text = re.sub(r"#", "", text)
    text = re.sub(r"https?://\S+", "", text)
    return text


for name in ("main", "benchmark"):
    df = pd.read_csv(PRIVATE_DIR / f"raw_{name}.csv", dtype={"id": str}, low_memory=False)
    cleaned = df[COLUMNS].copy()
    cleaned["texto_analisis"] = df["text"].astype(str).apply(clean_text)
    cleaned.to_csv(PRIVATE_DIR / f"cleaned_{name}.csv", index=False)
    print(f"{name}: {len(cleaned):,} rows")
