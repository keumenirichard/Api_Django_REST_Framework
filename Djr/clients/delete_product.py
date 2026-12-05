import requests

endpoint = 'http://127.0.0.1:8000/api/product/6/'


response = requests.delete(endpoint )
print(response.json())
print(response.status_code)