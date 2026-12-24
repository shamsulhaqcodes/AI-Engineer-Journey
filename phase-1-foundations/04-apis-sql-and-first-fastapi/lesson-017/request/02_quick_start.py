import requests

r = requests.get('https://api.github.com/events')

print(r.status_code)                   # Status Code of response
print(r.headers['content-type'])       # Headers of response
print(r.encoding)                      # Encoding of response
print(r.text)                          # Raw text response
print(r.json())                        # JSON parsed response