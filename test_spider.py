"""测试图书馆API - 使用正确的接口"""
import requests
import json

# 使用 groupResource/search 接口
url = 'https://findkwxy.libsp.com/find/groupResource/search'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Content-Type': 'application/json;charset=UTF-8',
    'Accept': 'application/json, text/plain, */*',
    'Referer': 'https://findkwxy.libsp.com/',
    'Origin': 'https://findkwxy.libsp.com'
}

# 根据实际API格式构造请求
payload = {
    "searchKey": "Python",
    "pageNum": 1,
    "pageSize": 10,
    "groupCode": "opac",
    "searchField": "all",
    "matchType": "any"
}

try:
    response = requests.post(url, json=payload, headers=headers, timeout=30)
    print(f"状态码: {response.status_code}")
    print(f"响应: {response.text[:1000]}")
except Exception as e:
    print(f'请求失败: {e}')

