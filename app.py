from flask import Flask, render_template, request
import requests
from model import predict_news

app = Flask(__name__)

API_KEY = "7b9cd4e83a7e47bfb60a320654344b3a"   # 🔑 Replace with your valid NewsAPI key
BASE_URL = "https://newsapi.org/v2/everything"

def fetch_news(query="India"):
    url = f"{BASE_URL}?q={query}&language=en&sortBy=publishedAt&apiKey={API_KEY}"
    response = requests.get(url)
    data = response.json()

    if data.get("status") != "ok":
        return [("Error fetching news", "Fake")]

    articles = data.get("articles", [])
    results = []
    for a in articles[:5]:  # fetch top 5 news
        title = a.get("title", "")
        if title:
            label = predict_news(title)
            results.append((title, label))
    return results

@app.route("/", methods=["GET", "POST"])
def index():
    news_results = []
    if request.method == "POST":
        keyword = request.form["keyword"]
        news_results = fetch_news(keyword)
    return render_template("index.html", results=news_results)

if __name__ == "__main__":
    app.run(debug=True)
