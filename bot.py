
import os
import time
import random
from newsapi import NewsApiClient
from dotenv import load_dotenv
import facebook
import google.generativeai as genai
from newspaper import Article, ArticleException

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")
FACEBOOK_ACCESS_TOKEN = os.getenv("FACEBOOK_ACCESS_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Configure Gemini
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

newsapi = NewsApiClient(api_key=NEWS_API_KEY)

USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0',
]

def get_foreign_affairs_news():
    """Fetches foreign affairs news articles."""
    try:
        all_articles = newsapi.get_everything(
            q='("international trade" OR "tariffs" OR "trade policy" OR "sanctions" OR "trade agreement") AND ("business" OR "economy")',
            sources='the-wall-street-journal,financial-times,the-economist,reuters,associated-press,business-insider,cnbc,fortune',
            language='en',
            sort_by='publishedAt',
            page_size=4
        )
        return all_articles['articles']
    except Exception as e:
        print(f"Error fetching news: {e}")
        return None

def summarize_article(article_url):
    """Fetches, extracts, and summarizes an article using newspaper4k."""
    try:
        print(f"Attempting to summarize URL: {article_url}")
        
        # Random sleep to mimic human behavior
        time.sleep(random.uniform(2, 5))

        article = Article(article_url)
        
        # Set detailed headers
        article.config.headers = {
            'User-Agent': random.choice(USER_AGENTS),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Referer': 'https://www.google.com/',
            'DNT': '1',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        }

        article.download()
        article.parse()

        text = article.text

        if not text or len(text.strip()) < 200:
            print("Could not extract substantial article text.")
            return "Could not extract substantial article text."

        print(f"Extracted text snippet: {text[:200]}...")

        model = genai.GenerativeModel("gemini-2.0-flash-lite")
        prompt = f"Please summarize the following article in 3-4 concise sentences, focusing on the key diplomatic and economic points:\n\n{text}"
        response = model.generate_content(prompt)
        return response.text.strip()

    except ArticleException as e:
        print(f"Error processing article with newspaper4k: {e}")
        return "Could not fetch or parse article."
    except Exception as e:
        print(f"An unexpected error occurred during summarization: {e}")
        return "Could not summarize article."

def post_to_facebook(message, link):
    """Posts a message and link to a Facebook page."""
    if not FACEBOOK_ACCESS_TOKEN:
        print("Facebook Access Token not found. Skipping post to Facebook.")
        return
    try:
        graph = facebook.GraphAPI(FACEBOOK_ACCESS_TOKEN)
        page_id = "854441724419331"
        graph.put_object(
            parent_object=page_id,
            connection_name="feed",
            message=message,
            link=link
        )
        print(f"Successfully posted article: {link}")
    except Exception as e:
        print(f"Error posting to Facebook: {e}")

def job():
    """Fetches news, summarizes, and posts each article individually."""
    print("Starting the news posting job...")
    articles = get_foreign_affairs_news()
    if not articles:
        print("No articles found.")
        return

    for article in articles:
        print(f"Processing article: {article['title']}")
        summary = summarize_article(article['url'])

        if summary and "Could not" not in summary:
            message = f"{article['title']}\n\n{summary}"
            post_to_facebook(message=message, link=article['url'])
            # Add a delay to avoid hitting API rate limits
            sleep_time = random.uniform(5, 10)
            print(f"Waiting for {sleep_time:.2f} seconds before processing next article...")
            time.sleep(sleep_time)
        else:
            print(f"Skipping article due to summarization issue: {article['title']}")
    
    print("Finished the news posting job.")
