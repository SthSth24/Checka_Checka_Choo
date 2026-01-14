import requests
import hashlib
from bs4 import BeautifulSoup

URL = "https://exemple.com"

def get_hash(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")

section = soup.find("div", id="alert alert-danger")

if section is None:
    raise Exception("No s'ha trobat la secció")

text_to_check = section.get_text(strip=True)

current_hash = get_hash(text_to_check)

print(current_hash)

