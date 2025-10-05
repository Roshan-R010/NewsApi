from flask import Flask, render_template, request
import mysql.connector
import requests

# --------------------------------------------
# 🔧 Flask App Setup
# --------------------------------------------
app = Flask(__name__)

# --------------------------------------------
# 🔐 API Keys Dictionary
# --------------------------------------------
API_KEYS = {
    "newsapi": "19ac75853949433b9f56fdb9ce669c60",
    "gnews": "f7e68075bc1c885a653adec07d09e090",
    "newsdata": "pub_b69966c44bbc418eb8203f03b44e3039",
    "worldnewsapi": "1951fba1647b4c16af6257b9108a88c5"
}

# --------------------------------------------
# 📦 Utility Function: Get API Link and Provider
# --------------------------------------------
def get_news_api_link(category: str, region: str, state: str = None):
    DB_USER = "root"
    DB_PASS = "Roshan2007"

    conn = mysql.connector.connect(
          host="localhost",
          user=DB_USER,
          password=DB_PASS,
          database="newsdb")

    cur = conn.cursor()

    if region.lower() == "state" and state:
        cur.execute(
            "SELECT link, provider FROM news_links WHERE category=%s AND region='state' AND state=%s",
            (category.lower(), state)
        )
    else:
        cur.execute(
            "SELECT link, provider FROM news_links WHERE category=%s AND region=%s",
            (category.lower(), region.lower())
        )

    result = cur.fetchone()
    cur.close()
    conn.close()
    return result if result else (None, None)

# --------------------------------------------
# 📰 Main Route: Display News
# --------------------------------------------
@app.route('/news/<category>/<region>')
def show_news(category, region):
    state = request.args.get('state') if region.lower() == "state" else None

    # Get link + provider from DB
    base_url, provider = get_news_api_link(category, region, state)

    if not base_url or not provider:
        return "No news API link found for this selection.", 404

    api_key = API_KEYS.get(provider)
    if not api_key:
        return "API key not found for provider.", 500

    # ✅ Attach API key depending on provider
    if provider == "newsdata":
        api_url = f"{base_url}&apikey={api_key}" if "?" in base_url else f"{base_url}?apikey={api_key}"
    elif provider == "gnews":
        api_url = f"{base_url}&token={api_key}" if "?" in base_url else f"{base_url}?token={api_key}"
    elif provider == "newsapi":
        api_url = f"{base_url}&apikey={api_key}" if "?" in base_url else f"{base_url}?apikey={api_key}"
    elif provider == "worldnewsapi":
        api_url = f"{base_url}&api-key={api_key}" if "?" in base_url else f"{base_url}?api-key={api_key}"
    else:
        return "Unknown provider in database.", 500

    # ✅ Fetch news
    try:
        print("Requesting:", api_url)
        response = requests.get(api_url)

        if response.status_code != 200:
            return f"Failed to fetch news. Status: {response.status_code}", 500

        data = response.json()

        # ✅ Extract articles correctly
        if provider == "newsdata":
            articles = data.get("results", [])
        elif provider == "worldnewsapi":
            articles = data.get("news", [])
        else:
            articles = data.get("articles", [])

        if not articles:
            return "No news found for this category and region.", 200

        # ✅ Send to HTML template
        return render_template(
            "news.html",
            news=articles,
            category=category,
            region=region,
            state=state
        )

    except Exception as e:
        return f"Error while fetching news: {str(e)}", 500

# --------------------------------------------
# 🏠 Home Page Route
# --------------------------------------------
@app.route('/')
def home():
    return "Welcome to the News Aggregator! Try /news/sports/world or /news/tech/india"

# --------------------------------------------
# 🚀 Start Flask Server
# --------------------------------------------
if __name__ == "__main__":
    print("Flask app running at http://127.0.0.1:5000/")
    app.run(debug=True)
