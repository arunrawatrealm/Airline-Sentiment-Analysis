from __future__ import annotations

import argparse
import csv
from pathlib import Path


TEXT_COLUMNS = ("text", "tweet", "content", "message", "body", "full_text")
SENTIMENT_COLUMNS = ("airline_sentiment", "sentiment", "label", "class")
DATE_COLUMNS = ("tweet_created", "created_at", "timestamp", "date")
ID_COLUMNS = ("tweet_id", "id", "status_id")
USER_COLUMNS = ("name", "username", "user", "screen_name", "author")

OUTPUT_COLUMNS = (
    "tweet_id",
    "airline_sentiment",
    "airline_sentiment_confidence",
    "negativereason",
    "negativereason_confidence",
    "airline",
    "airline_sentiment_gold",
    "name",
    "negativereason_gold",
    "retweet_count",
    "text",
    "tweet_coord",
    "tweet_created",
    "tweet_location",
    "user_timezone",
)


def find_column(fieldnames: list[str], candidates: tuple[str, ...]) -> str | None:
    lower_to_original = {field.lower(): field for field in fieldnames}
    for candidate in candidates:
        if candidate in lower_to_original:
            return lower_to_original[candidate]
    return None


def normalize_sentiment(value: str) -> str:
    normalized = value.strip().lower()
    if normalized in {"positive", "negative", "neutral"}:
        return normalized
    return ""


def convert(input_path: Path, output_path: Path) -> int:
    with input_path.open(newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames is None:
            raise ValueError("Input CSV must include a header row.")

        text_column = find_column(reader.fieldnames, TEXT_COLUMNS)
        if text_column is None:
            raise ValueError(
                "Input CSV must include one text column: "
                + ", ".join(TEXT_COLUMNS)
                + "."
            )

        sentiment_column = find_column(reader.fieldnames, SENTIMENT_COLUMNS)
        date_column = find_column(reader.fieldnames, DATE_COLUMNS)
        id_column = find_column(reader.fieldnames, ID_COLUMNS)
        user_column = find_column(reader.fieldnames, USER_COLUMNS)

        with output_path.open("w", newline="", encoding="utf-8") as target:
            writer = csv.DictWriter(target, fieldnames=OUTPUT_COLUMNS)
            writer.writeheader()

            count = 0
            for row in reader:
                text = row.get(text_column, "").strip()
                if not text:
                    continue

                writer.writerow(
                    {
                        "tweet_id": row.get(id_column, "") if id_column else "",
                        "airline_sentiment": normalize_sentiment(
                            row.get(sentiment_column, "") if sentiment_column else ""
                        ),
                        "airline_sentiment_confidence": "",
                        "negativereason": "",
                        "negativereason_confidence": "",
                        "airline": "",
                        "airline_sentiment_gold": "",
                        "name": row.get(user_column, "") if user_column else "",
                        "negativereason_gold": "",
                        "retweet_count": "",
                        "text": text,
                        "tweet_coord": "",
                        "tweet_created": row.get(date_column, "") if date_column else "",
                        "tweet_location": "",
                        "user_timezone": "",
                    }
                )
                count += 1

    return count


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convert reviewed tweet exports into the airline CSV shape."
    )
    parser.add_argument("input_csv", type=Path)
    parser.add_argument("output_csv", type=Path)
    args = parser.parse_args()

    count = convert(args.input_csv, args.output_csv)
    print(f"Wrote {count} reviewed tweet rows to {args.output_csv}")


if __name__ == "__main__":
    main()
