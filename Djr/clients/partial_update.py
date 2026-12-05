import requests

endpoint = 'http://127.0.0.1:8000/api/product/7/'

data={
    "name":"pastèque",
    "price":3.90,

}

response = requests.patch(endpoint, json=data)
print(response.json())
print(response.status_code)