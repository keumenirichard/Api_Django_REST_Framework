import requests

endpoint = 'http://127.0.0.1:8000/api/product/'

data={
    "name":"ananas",
    "price":1.90,
    "description":"fruit",
     "email":"keumenialbertini@gmail.com"
}

response = requests.post(endpoint, json=data)
print(response.json())
print(response.status_code)