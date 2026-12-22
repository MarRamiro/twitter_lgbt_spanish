"""
Step 1. Collect the tweets with Twitterapi.io.

Output: data/private/raw_main.csv and data/private/raw_benchmark.csv
Needs:  a Twitterapi.io API key
"""
import csv
import os
import random
import time
from pathlib import Path

import requests

api_key = "XXXXXX"  # Replace this with your Twitterapi.io API key

PRIVATE_DIR = Path(__file__).resolve().parent.parent / "data" / "private"
CURSOR_FILE = PRIVATE_DIR / "cursor_data.csv"  # allows the collection to be resumed
YEARS = range(2015, 2026)

# Keywords of the Main Dataset. They are divided into four blocks because the full
# list is too long for a single query. A tweet can be found by more than one block,
# so repeated tweets are removed in step 4.
KEYWORD_BLOCKS = [
    (
        'bisexual OR bisexuales OR homosexual OR homosexuales OR cisheteros OR cishetero OR '
        'transfobia OR transfobo OR transfoba OR transfobas OR transfobos OR transfobico OR '
        'transfobicos OR transfobica OR transfobicas OR transexual OR transexuales OR '
        'transgenero OR transgeneros OR trans OR transes OR maricon OR maricones OR maricona '
        'OR mariconas OR gays OR gay'
    ),
    (
        'lesbiana OR lesbianas OR travesti OR travestis OR marimacho OR marimachos OR '
        'marimacha OR marimachas OR maricas OR marica OR travelo OR travelos OR travelas OR '
        'travela OR tortillera OR tortilleras OR homofobo OR homofobico OR homofobica OR '
        'homofobicos OR homofobicas OR homofoba OR homofobos OR homofobas OR homofobia'
    ),
    (
        'bollera OR bolleras OR bollerones OR bolleron OR cis OR queer OR queers OR drags OR '
        'drag OR cisgenero OR cisgeneros OR heteros OR hetero OR lgbt OR lgtb OR lgtbq OR '
        'lgtbi OR lgtbqia OR lgtbia OR lgbt+ OR lgtb+ OR lgtbq+ OR lgtbi+ OR lgtbqia+ OR '
        'lgtbia+ OR homo OR homos OR mariquita OR mariquitas OR arromantico OR arromanticos '
        'OR arromantica OR arromanticas'
    ),
    (
        'hetero OR heteros OR heteras OR hetera OR heterosexual OR heterosexuales OR '
        'pansexuales OR pansexual OR intersex OR interexs OR intersexual OR asexual OR '
        'asexuales OR demisexual OR demisexuales OR afeminados OR afeminado OR "no binario" '
        'OR "no binarios" OR "no binarias" OR "no binaria" OR "no binarie" OR "no binaries" '
        'OR "genero fluido" OR "disforia de genero"'
    ),
]


def read_cursor_from_csv(query, csv_file):
    """
    Reads the last cursor saved in the CSV file for the given query.
    
    Args:
        query (str): The search query.
        csv_file (str): The CSV file where the last cursor is stored.
        
    Returns:
        str: The stored cursor, or None if it does not exist.
    """
    if os.path.exists(csv_file):
        with open(csv_file, 'r', newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row['query'] == query:
                    return row['cursor']
    return None


def write_cursor_to_csv(query, cursor, csv_file):
    """
    Saves or updates the cursor in the CSV file for the given query.
    
    Args:
        query (str): The search query.
        cursor (str): The cursor to save.
        csv_file (str): The CSV file where the cursor is stored.
    """
    rows = []

    # Read the file if it already exists
    if os.path.exists(csv_file):
        with open(csv_file, 'r', newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            rows = list(reader)

        # Remove any row with the same query (to avoid duplicates)
        rows = [row for row in rows if row['query'] != query]

    # Add the new cursor for the query
    rows.append({'query': query, 'cursor': cursor})

    # Overwrite the file with the updated rows
    with open(csv_file, 'w', newline='', encoding='utf-8') as f:
        fieldnames = ['query', 'cursor']
        writer = csv.DictWriter(f, fieldnames=fieldnames)

        # Write the header only once
        writer.writeheader()

        # Write the rows
        writer.writerows(rows)


def fetch_twitter_data(query, cursor=None, max_retries=3, retry_delay=5):
    """
    Fetch data from Twitter API with pagination support
    
    Args:
        query (str): Search query
        cursor (str, optional): Pagination cursor, default is None
        max_retries (int): Maximum number of retry attempts
        retry_delay (int): Delay between retries in seconds
    
    Returns:
        dict: Data returned from the API
    """
    url = 'https://api.twitterapi.io/twitter/tweet/advanced_search'
    headers = {
        'x-api-key': api_key
    }

    params = {
        'query': query,
        "queryType": "Latest"
    }

    if cursor and cursor != 'null':
        params['cursor'] = cursor

    for attempt in range(max_retries):
        try:
            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Request error (attempt {attempt+1}/{max_retries}): {e}")
            if attempt < max_retries - 1:
                print(f"Waiting {retry_delay} seconds before retrying...")
                time.sleep(retry_delay)
            else:
                print("Maximum retry attempts reached, giving up")
                raise


def fetch_all_tweets(query, output_file, max_pages=None, csv_file=CURSOR_FILE):
    """
    Get all tweets matching the query, handling pagination and saving cursor
    
    Args:
        query (str): Search query
        output_file (str): The CSV file where the tweets are saved
        max_pages (int, optional): Maximum number of pages to fetch, None means fetch all
        csv_file (str): The CSV file to store and read the cursor
        
    Returns:
        list: All tweets retrieved
    """
    all_tweets = []
    
    # Read the last cursor from CSV file
    cursor = read_cursor_from_csv(query, csv_file)
    if cursor and cursor.startswith("FINISHED"):
        print(f"Already completed: '{query}'")
        return all_tweets

    page_count = 0

    print(f"Starting to fetch tweets for query: '{query}'")

    while True:
        page_count += 1
        if max_pages and page_count > max_pages:
            print(f"Reached maximum page limit ({max_pages})")
            break

        print(f"Fetching page {page_count}, cursor: {cursor}")

        try:
            data = fetch_twitter_data(query, cursor)

            # Extract tweets
            if 'tweets' in data and data['tweets']:
                tweets_in_page = data['tweets']
                all_tweets.extend(tweets_in_page)
                print(f"Retrieved {len(tweets_in_page)} tweets in this page")
                json_to_csv(tweets_in_page, output_file)
            else:
                print("No tweets found in this page")

            # Check if there's a next page
            if data.get('has_next_page') and data.get('next_cursor'):
                cursor = data['next_cursor']
                print(f"Found next page, cursor: {cursor}")
                time.sleep(1)  # Delay to avoid too frequent requests
                write_cursor_to_csv(query, cursor, csv_file)
            else:
                print("No more pages")
                write_cursor_to_csv(query, "FINISHED", csv_file)
                break

        except Exception as e:
            print(f"Error while fetching tweets: {e}")
            break

    print(f"Total tweets retrieved: {len(all_tweets)}")
    return all_tweets


def json_to_csv(tweet_data, csv_file):
    """Converts a list of tweets in JSON format to a CSV file and appends the data to the existing file."""
    if isinstance(tweet_data, dict) and "tweets" in tweet_data:
        tweet_data = tweet_data["tweets"]

    fieldnames = [
        'id', 'url', 'text', 'createdAt', 'source', 'lang', 'retweetCount', 'replyCount',
        'likeCount', 'quoteCount', 'viewCount', 'bookmarkCount', 'isReply', 
        'conversationId', 'inReplyToId', 'inReplyToUserId', 'inReplyToUsername',
        'author_id', 'author_username', 'author_name', 'author_verified', 'author_blue_verified',
        'author_followers', 'author_following', 'author_tweets', 'author_description',
        'author_location', 'author_createdAt', 'author_profilePicture', 'author_coverPicture',
        'media_urls', 'hashtags', 'user_mentions', 'author_isAutomated', 'author_fastFollowersCount',
        'author_favouritesCount', 'author_hasCustomTimelines', 'author_statusesCount', 'author_profile_bio',
        'place_id', 'place_type', 'place_full_name', 'place_country_code', 'place_country'
    ]

    with open(csv_file, 'a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)

        if f.tell() == 0:
            writer.writeheader()

        for tweet in tweet_data:
            author = tweet.get('author', {})
            place = tweet.get('place', {})
            media_urls = []
            if 'extendedEntities' in tweet and 'media' in tweet['extendedEntities']:
                media_urls = [m.get('media_url_https', '') for m in tweet['extendedEntities']['media']]

            hashtags = [h.get('text', '') for h in tweet.get('entities', {}).get('hashtags', [])]
            user_mentions = [um.get('screen_name', '') for um in tweet.get('entities', {}).get('user_mentions', [])]

            def escape_text(text):
                if isinstance(text, str):
                    text = text.replace('"', '""')
                    text = text.replace("\n", " ")
                    text = text.replace("\r", "")
                return text

            writer.writerow({
                'id': tweet.get('id'),
                'url': tweet.get('url'),
                'text': escape_text(tweet.get('text', '')),
                'createdAt': tweet.get('createdAt'),
                'source': tweet.get('source'),
                'lang': tweet.get('lang'),
                'retweetCount': tweet.get('retweetCount', 0),
                'replyCount': tweet.get('replyCount', 0),
                'likeCount': tweet.get('likeCount', 0),
                'quoteCount': tweet.get('quoteCount', 0),
                'viewCount': tweet.get('viewCount', 0),
                'bookmarkCount': tweet.get('bookmarkCount', 0),
                'isReply': tweet.get('isReply', False),
                'conversationId': tweet.get('conversationId'),
                'inReplyToId': tweet.get('inReplyToId'),
                'inReplyToUserId': tweet.get('inReplyToUserId'),
                'inReplyToUsername': tweet.get('inReplyToUsername'),
                'author_id': author.get('id'),
                'author_username': author.get('userName'),
                'author_name': author.get('name'),
                'author_verified': author.get('isVerified', False),
                'author_blue_verified': author.get('isBlueVerified', False),
                'author_followers': author.get('followers', 0),
                'author_following': author.get('following', 0),
                'author_tweets': author.get('statusesCount', 0),
                'author_description': escape_text(author.get('description', '')),
                'author_location': escape_text(author.get('location', '')),
                'author_createdAt': author.get('createdAt', ''),
                'author_profilePicture': author.get('profilePicture', ''),
                'author_coverPicture': author.get('coverPicture', ''),
                'media_urls': "; ".join(media_urls),
                'hashtags': "; ".join(hashtags),
                'user_mentions': "; ".join(user_mentions),
                'author_isAutomated': author.get('isAutomated', False),
                'author_fastFollowersCount': author.get('fastFollowersCount', 0),
                'author_favouritesCount': author.get('favouritesCount', 0),
                'author_hasCustomTimelines': author.get('hasCustomTimelines', False),
                'author_statusesCount': author.get('statusesCount', 0),
                'author_profile_bio': escape_text(author.get('profile_bio', '')),
                'place_id': place.get('id', 0),
                'place_type': place.get('place_type', 0),
                'place_full_name': escape_text(place.get('full_name', '')),
                'place_country_code': place.get('country_code', 0),
                'place_country': place.get('country', 0)
            })


def collect_main():
    """Tweets with LGBTQIA+ terms, posted on June 28 of each year."""
    for block in KEYWORD_BLOCKS:
        for year in YEARS:
            query = f"({block}) lang:es until:{year}-06-28_23:59:59_UTC since:{year}-06-28_00:00:01_UTC"
            fetch_all_tweets(query, PRIVATE_DIR / "raw_main.csv")


def collect_benchmark():
    """
    Tweets with three common Spanish words, posted during one random minute of each
    hour. The same minutes are used in every year. Each run adds one more minute per
    hour, and the Benchmark Dataset combines the results of several runs.
    """
    for hour in range(0, 24):
        minute = random.randint(1, 59)
        second = random.randint(1, 59)
        for year in YEARS:
            query = (f"(ser OR todos OR algo) lang:es "
                     f"until:{year}-06-28_{hour}:{minute:02d}:{second:02d}_UTC "
                     f"since:{year}-06-28_{hour}:{minute - 1:02d}:{second:02d}_UTC")
            fetch_all_tweets(query, PRIVATE_DIR / "raw_benchmark.csv")


if __name__ == "__main__":
    collect_main()
    collect_benchmark()
