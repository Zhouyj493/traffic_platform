import requests

KEY = "eefb1f79e470071239698b85f3da80f2"

# 测试交通态势API
url = f"https://restapi.amap.com/v3/traffic/status/circle?key={KEY}&location=116.397428,39.90923&radius=8000&level=4"

print("正在请求...")
resp = requests.get(url)
print(resp.json())