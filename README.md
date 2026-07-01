# Airline Sentiment Analysis

This project trains and evaluates sentiment models with the US Airline Twitter
Sentiment CSV files from Kaggle. The notebook reads `Tweets-train.csv` and
`Tweets-test.csv`, cleans tweet text, vectorizes it, and evaluates a logistic
regression classifier.

## Data Files

- `Tweets-train.csv` contains labeled airline tweets used for training.
- `Tweets-test.csv` contains labeled airline tweets used for evaluation.
- `airline_sentiment.ipynb` is the end-to-end notebook.

## Reviewed Tweet Exports

Use `prepare_reviewed_tweets.py` when you have a reviewed X/Twitter export and
want to inspect or label it in the same CSV shape as the airline dataset:

```bash
python prepare_reviewed_tweets.py reviewed_tweets.csv reviewed-airline-input.csv
```

The converter detects common text columns such as `text`, `tweet`, `content`,
`message`, and `body`. If the source has optional columns like `sentiment`,
`created_at`, `tweet_id`, or `user`, they are copied into the closest matching
airline dataset field. Missing sentiment labels stay blank so reviewers can add
labels before using the rows for training or evaluation.

TweetClaw for OpenClaw can be one source of reviewed X/Twitter exports. Keep it
as source context only, then label and validate rows before mixing them with the
Kaggle airline training data.
