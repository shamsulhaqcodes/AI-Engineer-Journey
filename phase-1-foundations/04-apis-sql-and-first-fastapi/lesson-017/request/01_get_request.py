import requests

r = requests.get("https://requests.readthedocs.io")
print(r.text)

with open("index.html", "w") as f:
    f.write(r.text)
    