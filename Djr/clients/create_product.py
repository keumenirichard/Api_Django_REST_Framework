import requests

endpoint = 'http://127.0.0.1:8000/api/product/'

data={
    "name":"concombre",
    "price":3.90,
    "description":"legume",
    "email":"keumenialbertini@gmail.com"
}

response = requests.post(endpoint, json=data)
print(response.json())
print(response.status_code)