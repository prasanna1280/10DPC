##import requests
##import time
##import webbrowser


##time.sleep(5)
##webbrowser.open("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
'''
try:
    output = requests.get("https://www.google.com", timeout=10)
    print("Status:", output.status_code)
except Exception as e:
    print("Request failed:", type(e).__name__, e)'''

# import requests
# from bs4 import BeautifulSoup

# response = requests.get("https://www.google.com")
# print(response.status_code)

# soup = BeautifulSoup(response.text, "html.parser")
# print(soup.title)

# from pathlib import Path

# folder = Path("data")
# folder.mkdir(exist_ok=True)

# file_path = folder / "example.txt"
# file_path.write_text("Hello Python")

# print(file_path.read_text())

# from collections import Counter

# letters = Counter("programming")
# print(letters)

# import json

# person = {"name": "Alice", "age": 25}

# text = json.dumps(person)
# print(text)

# data = json.loads(text)
# print(data["name"])

from datetime import datetime, timedelta

now = datetime.now()
tomorrow = now + timedelta(days=1)

print(now)
print(tomorrow)