import requests

endpoint = 'http://127.0.0.1:8000/api/product/2/'

data={
    "name":"orange",
    "price":2.90,
    "description":"fruit",
     "email":"keumenialbertini@gmail.com"
}

response = requests.put(endpoint, json=data)
print(response.json())
print(response.status_code)