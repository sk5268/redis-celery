import time
import requests

response = requests.get("http://127.0.0.1:5000/api")
data = response.json()
tid = data['tid']

print(tid)

for i in range(1, 31):
    print(f"Time: {i}s")
    
    response = requests.get(f"http://127.0.0.1:5000/status/{tid}")
    data = response.json()
    
    if data['data'] == "processing":
        time.sleep(1)
    else:
        print(data)
        break