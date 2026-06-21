#!/usr/bin/env python3
"""Convert TweetClaw-style exports into this project's CSV format."""

from __future__ import annotations

import argparse
import csv
import json
from collections.abc import Iterable
from pathlib import Path
from typing import Any


TEXT_FIELDS = (
    "text",
    "tweet_text",
    "tweetText",
    "full_text",
    "fullText",
    "content",
    "message",
)
SENTIMENT_FIELDS = (
    "sentiment",
    "label",
    "sentiment_label",
    "sentimentLabel",
    "polarity",
)
ID_FIELDS = ("id", "tweet_id", "tweetId", "post_id", "postId")
SENTIMENT_MAP = {
    "positive": "positive",
    "pos": "positive",
    "1": "positive",
    "negative": "negative",
    "neg": "negative",
    "-1": "negative",
    "neutral": "neutral",
    "neu": "neutral",
    "0": "neutral",
}


def load_records(path: Path) -> list[dict[str, Any]]:
    if path.suffix.lower() == ".csv":
        with path.open(newline="", encoding="utf-8") as handle:
            return [dict(row) for row in csv.DictReader(handle)]

    text = path.read_text(encoding="utf-8").strip()
    if not text:
        return []

    try:
        value = json.loads(text)
    except json.JSONDecodeError:
        return load_jsonl_records(text)

    if isinstance(value, list):
        return [item for item in value if isinstance(item, dict)]
    if isinstance(value, dict):
        for key in ("tweets", "items", "results", "data", "records"):
            items = value.get(key)
            if isinstance(items, list):
                return [item for item in items if isinstance(item, dict)]
        return [value]
    return []


def load_jsonl_records(text: str) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        value = json.loads(stripped)
        if isinstance(value, dict):
            records.append(value)
    return records


def first_string(record: dict[str, Any], fields: Iterable[str]) -> str:
    for field in fields:
        value = record.get(field)
        if value is None:
            continue
        text = str(value).strip()
        if text:
            return text
    return ""


def normalize_sentiment(value: str, default_sentiment: str | None) -> str:
    if not value:
        return default_sentiment or ""
    return SENTIMENT_MAP.get(value.lower(), "")


def convert_records(
    records: Iterable[dict[str, Any]], default_sentiment: str | None
) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    seen: set[str] = set()

    for record in records:
        text = first_string(record, TEXT_FIELDS)
        sentiment = normalize_sentiment(
            first_string(record, SENTIMENT_FIELDS), default_sentiment
        )
        if not text or not sentiment:
            continue

        dedupe_key = first_string(record, ID_FIELDS) or text
        if dedupe_key in seen:
            continue

        seen.add(dedupe_key)
        rows.append({"text": text, "sentiment": sentiment})

    return rows


def write_rows(path: Path, rows: Iterable[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=("text", "sentiment"))
        writer.writeheader()
        writer.writerows(rows)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert TweetClaw JSON, JSONL, or CSV exports to text,sentiment CSV."
    )
    parser.add_argument("input", type=Path, help="TweetClaw JSON, JSONL, or CSV export")
    parser.add_argument(
        "output",
        type=Path,
        nargs="?",
        default=Path("data/social_media_data.csv"),
        help="Output CSV path, defaults to data/social_media_data.csv",
    )
    parser.add_argument(
        "--default-sentiment",
        choices=("positive", "neutral", "negative"),
        help="Use this sentiment when a row has text but no label",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows = convert_records(load_records(args.input), args.default_sentiment)
    write_rows(args.output, rows)
    print(f"Wrote {len(rows)} rows to {args.output}")


if __name__ == "__main__":
    main()
