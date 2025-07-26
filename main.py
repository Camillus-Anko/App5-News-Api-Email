import requests
from send_email import send_email

api_key = "c4f086eb65a347eabac592429a777b5f"

topic = "tesla"

url = "https://newsapi.org/v2/everything?"\
    f"q={topic}&" \
    "from=2025-06-26&" \
    "sortBy=publishedAt&" \
    "apiKey=c4f086eb65a347eabac592429a777b5f&" \
    "language=en"


# Make request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

# Access the article titles and description
body = ""

#Give me only 20 articles
for article in content["articles"][:20]:
    if article["title"] is not None:
        body = "Subject: Today's news"\
             + "\n" + body + article["title"] + "\n" \
             + article["description"] \
             + "\n" + article["url"] +  2*"\n"

body = body.encode("utf-8")
send_email(message=body)