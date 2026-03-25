import requests

for suffix in ['ip', 'user-agent', 'anything']:
    r = requests.get(f"https://httpbin.org/{suffix}")
    r.raise_for_status()
    data = r.json()   
    print(f"{suffix}: {data}")  

# payload = {"key": 123}

# resp = requests.post("https://httpbin.org/post", json=payload)
# resp.raise_for_status()

# data = resp.json()
# print("Server saw JSON:", data["json"])   # {'key': 'value'}