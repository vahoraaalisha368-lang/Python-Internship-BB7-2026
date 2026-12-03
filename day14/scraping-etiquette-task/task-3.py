import requests

url = "https://httpbin.org/headers"

headers = {
    "User-Agent": "MyStudyBot/1.0"
}

response = requests.get(url, headers=headers)

data = response.json()

print(data)

print("User-Agent:", data["headers"]["User-Agent"])