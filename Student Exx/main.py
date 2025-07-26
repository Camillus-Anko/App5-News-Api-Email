import requests
from send_email import send_email

api_key = "c4f086eb65a347eabac592429a777b5f"

url = "https://newsapi.org/v2/everything?q=tesla&" \
"from=2025-06-26&sortBy=publishedAt&apiKey=" \
"c4f086eb65a347eabac592429a777b5f"


# Make request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

# Access the article titles and description
body = ""
for article in content["articles"]:
    if article["title"] is not None:
        body = body + article["title"] + "\n" + str(article["description"]) + 2*"\n"

body = body.encode("utf-8")
send_email(message=body)