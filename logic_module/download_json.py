import requests
import json

# Можно сделать, конечно, без загрузки себе локально всего набора
# Но зачем отправлять лишние запросы на сервер при тестировании своего локального функционала...
URL = "https://cdn.jsdelivr.net/gh/akabab/superhero-api@0.3.0/api/all.json"

def download(url: str) -> int:

    response = requests.get(url=url)
    data: list = response.json()

    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    return response.status_code

    
download(url=URL)