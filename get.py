import requests

#Api url
url="https://fastapi-todos-server.onrender.com/todos"

#send get request
response=requests.get(url)

#Parse JSON response
data=response.json()
print("Response JSON")
print(data)