import requests
import time

urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/2",
    "https://jsonplaceholder.typicode.com/posts/3"
]

for url in urls:
    response = requests.get(url)

    print("URL:", url)
    print("Status Code:", response.status_code)

    time.sleep(2)