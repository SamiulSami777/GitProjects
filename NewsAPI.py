# Import required libraries
import requests              # To make API calls
import time                  # To add delay
from openai import OpenAI    # OpenAI client for AI summarization

# Initialize OpenAI client with API key
client = OpenAI(api_key="YOUR_API_KEY_HERE")

# News API key
api_key = "YOUR_NEWS_API_KEY"

# API URLs
top_headlines_url = "https://newsapi.org/v2/top-headlines"
everything_url = "https://newsapi.org/v2/everything"

# Menu options shown to user
menu = [
    "1. Headlines",
    "2. Search News Articles",
    "3. AI News Summarizer",
    "4. Exit"
]

# Function to print menu
def print_menu():
    for item in menu:
        print(item)

# Function to get top headlines from News API
def get_top_headlines(country, category):
    params = {
        "country": country,     # Country filter
        "category": category,   # Category filter (sports, business, etc.)
        "apikey": api_key       # API key
    }
    try:
        # Send GET request
        response = requests.get(top_headlines_url, params=params, timeout=10)
        response.raise_for_status()  # Raises error if request fails

        data = response.json()  # Convert response to JSON

        # Check if API returned success
        if data.get("status") != "ok":
            print(f"Error: {data['message']}")
            return []

        return data.get("articles", [])  # Return list of articles

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

# Function to print headlines nicely
def print_top_headlines(articles):
    if not articles:
        print("No articles found.")
        return

    # Loop through articles and print details
    for i, article in enumerate(articles, start=1):
        print(f"\nArticle {i}")
        print("Title:", article.get("title", "N/A"))
        print("Source:", article.get("source", {}).get("name", "N/A"))
        print("Published:", article.get("publishedAt", "N/A"))
        print("URL:", article.get("url", "N/A"))

# Function to search articles using keywords, language, domains
def search_by_tools(keywords, language, domains):
    params = {
        "apiKey": api_key,
        "q": keywords,     # Search keywords
        "language": language,
        "domains": domains,
    }

    try:
        response = requests.get(everything_url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        if data.get("status") != "ok":
            print(f"Error: {data['message']}")
            return []

        return data.get("articles", [])

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return []

# Function to print searched articles
def print_search_articles(news):
    if not news:
        print("No articles found.")
        return

    for i, article in enumerate(news, start=1):
        print(f"\nArticle {i}")
        print("Title:", article.get("title", "N/A"))
        print("Keywords:", article.get("keywords", "N/A"))
        print("Source:", article.get("source", "N/A"))
        print("Published:", article.get("publishedAt", "N/A"))
        print("URL:", article.get("url", "N/A"))
        print("Content:", article.get("description", "N/A"))

# Function to summarize a selected article using AI
def news_summary(article):
    if not article:
        print("Nothing to summarize.")
        return

    time.sleep(2)  # Small delay to avoid hitting API limits

    # Extract article details
    title = article.get("title", "N/A")
    source = article.get("source", "N/A")
    url = article.get("url", "N/A")

    # Format input for AI
    article_search = f"Title: {title}\nSource: {source}\nUrl: {url}"

    # Prompt instructions for AI
    prompt = """ Summarize the following news article clearly and concisely.
    Requirements:
        - Provide a short overall summary (3–5 sentences)
        - Highlight the main topics or trends
        - Keep the language simple and neutral
        - Do not add opinions or outside information
    """

    try:
        # Send request to OpenAI
        response = client.responses.create(
            model="gpt-5.2",
            instructions=prompt,
            input=article_search
        )

        # Print AI-generated summary
        print(response.output_text)

    except Exception as e:
        print("API Error:", e)

# Main function - runs the program
def main():
    news = []      # Stores searched articles
    articles = []  # Stores headline articles

    while True:
        print_menu()  # Show menu

        choice = input("\nWhat would you like to use? ")

        # OPTION 1: Get top headlines
        if choice == "1":
            category = input("Enter Category (business, sports, technology, science, movies: ").lower()
            country = input("Enter Country (us, uk, ae, bd, pk, in, ca): ").lower()

            articles = get_top_headlines(country=country, category=category)
            print_top_headlines(articles)

        # OPTION 2: Search articles
        elif choice == "2":
            language = input("Enter Language: ").lower()
            domains = input("Enter Domains: ").lower()
            keywords = input("Enter Keywords: ").lower()

            # Default values if user enters nothing
            if not language and not domains and not keywords:
                language = "en"
                domains = "foxnews.com"
                keywords = "bitcoin"

            news = search_by_tools(language=language, domains=domains, keywords=keywords)
            print_search_articles(news)

        # OPTION 3: Summarize article
        elif choice == "3":
            article_choice = int(input("Enter Article Number: ")) - 1

            if articles:
                if 0 <= article_choice < len(articles):
                    news_summary(articles[article_choice])
                else:
                    print("Invalid article number")

            elif news:
                if 0 <= article_choice < len(news):
                    news_summary(news[article_choice])
                else:
                    print("Invalid article number")

            else:
                print("No articles available. Fetch news first.")

        # OPTION 4: Exit program
        elif choice == "4":
            print("\n===================================")
            print(" Thank you for using the News App ")
            print(" Goodbye! ")
            print("=====================================")
            break

# Run program
if __name__ == "__main__":
    main()


















