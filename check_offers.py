import requests
import json
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://travel.bolliereventsgroup.com/destinacii/egipet/104"

response = requests.get(
    url,
    timeout=30,
    headers={"User-Agent": "Mozilla/5.0"}
)
response.raise_for_status()
response.encoding = "utf-8"
soup = BeautifulSoup(response.text, "html.parser")

def get_text(element, selector):
    node = element.select_one(selector)
    return node.get_text(" ", strip=True) if node else None

offers = []

for item in soup.select("a.offer-item[href]"):
    offers.append({
        "destination": "Египет",
        "title": get_text(item, "h2.title"),
        "transport": get_text(item, ".transport"),
        "duration": get_text(item, ".info.location"),
        "date": get_text(item, ".info.date"),
        "price_from": get_text(item, ".prices"),
        "url": urljoin(url, item["href"])
    })

if not offers:
    raise RuntimeError("No offers found")

with open("offers_egypt.json", "w", encoding="utf-8") as file:
    json.dump(offers, file, ensure_ascii=False, indent=2)

print("Total offers:", len(offers))
print(json.dumps(offers[:3], ensure_ascii=False, indent=2))
