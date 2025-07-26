import requests

api_key = "c4f086eb65a347eabac592429a777b5f"

url = "https://newsapi.org/v2/everything?q=tesla&" \
"from=2025-06-26&sortBy=publishedAt&apiKey=" \
"c4f086eb65a347eabac592429a777b5f"

# Make  request
request = requests.get(url)

# Get a dictionary with data

content = request.json()

# Access the article titles and description

for article in content["articles"]:
    print(article['title'])
    print(article['description'])

    

# print(type(content)) #<class 'str'>