"""
Step 3. Score the tweets with Perspective API.

Input:  data/private/cleaned_main.csv and data/private/cleaned_benchmark.csv
Output: data/private/Main.csv and data/private/Benchmark.csv
Needs:  a Perspective API key

Google has announced that Perspective API will close on December 31, 2026. After that
date this script can no longer be run, and it is kept to document how the scores were
obtained. The scores are available in Zenodo.
"""
import time
from pathlib import Path

import pandas as pd
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

API_KEY = "XXXXXX"  # Replace this with your Perspective API key

PRIVATE_DIR = Path(__file__).resolve().parent.parent / "data" / "private"

# Build the API client using the API key
client = build(
    "commentanalyzer",  # Service name
    "v1alpha1",  # API version
    developerKey=API_KEY,  # API key for authentication
    static_discovery=False  # Use dynamic discovery for flexibility
)


def analyze_toxicity(text):
    # Make the request to the Perspective API
    request = {
        'comment': {'text': text},
        'languages': ['es'],  # Specify that comments are in Spanish
        'requestedAttributes': {
            'TOXICITY': {},
            'SEVERE_TOXICITY': {},
            'IDENTITY_ATTACK': {},
            'INSULT': {},
            'PROFANITY': {},
            'THREAT': {}
        }  # Request evaluation of all attributes
    }
    
    # Execute the analysis
    response = client.comments().analyze(body=request).execute()
    
    # Extract attribute scores from the response
    attribute_scores = {
        'toxicity': response['attributeScores']['TOXICITY']['summaryScore']['value'],
        'severe_toxicity': response['attributeScores']['SEVERE_TOXICITY']['summaryScore']['value'],
        'identity_attack': response['attributeScores']['IDENTITY_ATTACK']['summaryScore']['value'],
        'insult': response['attributeScores']['INSULT']['summaryScore']['value'],
        'profanity': response['attributeScores']['PROFANITY']['summaryScore']['value'],
        'threat': response['attributeScores']['THREAT']['summaryScore']['value']
    }
    
    return attribute_scores


# Function with retries in case of 429 error (quota limit reached)
def analyze_toxicity_with_retry(text, retries=3, wait_time=60):
    for attempt in range(retries):
        try:
            return analyze_toxicity(text)  # Call the function that makes the request
        except HttpError as e:
            if e.resp.status == 429:  # Check if the error is due to quota limit
                print(f"Quota exceeded. Waiting {wait_time} seconds before retrying...")
                time.sleep(wait_time)  # Wait before retrying
            else:
                raise e  # If it’s not a quota error, re-raise
    print("Maximum number of retries reached.")
    return None  # Return None if it was not possible to get a result after retries


def score_file(input_file, output_file):
    """Score each tweet and save it immediately, so that the process can be resumed."""
    df = pd.read_csv(input_file, dtype={"id": str}, low_memory=False)
    done = len(pd.read_csv(output_file, usecols=["id"])) if output_file.exists() else 0

    for index in range(done, len(df)):
        if index % 100 == 0:
            print(f"Processing tweet {index + 1}/{len(df)}...")
        row = df.iloc[[index]].copy()
        scores = analyze_toxicity_with_retry(row["texto_analisis"].iloc[0])
        for attribute in ("toxicity", "severe_toxicity", "identity_attack", "insult", "profanity", "threat"):
            row[attribute] = scores[attribute] if scores else None
        row.to_csv(output_file, mode="a", header=not output_file.exists(), index=False)


if __name__ == "__main__":
    score_file(PRIVATE_DIR / "cleaned_main.csv", PRIVATE_DIR / "Main.csv")
    score_file(PRIVATE_DIR / "cleaned_benchmark.csv", PRIVATE_DIR / "Benchmark.csv")
