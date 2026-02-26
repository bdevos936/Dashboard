# Dashboard
## Description

The dashboard microservice provides dashboard data using REST API. Currently sample data is coded in the Flask Microservice, but eventually will pull data from a seperate microservice. 

It supports the following stories:

1. View Dashboard Summary
2. Search for specific terms
3. Refresh Dashboard to retrieve updated information.

Communication is conducted over HTTP using JSON

BASE URL = http://localhost:8000

## Communication Contract
All responses return:

Content-Type: application/json

## Endpoint 1 - Dashboard View

Request:

````GET /dashboard````

No JSON body (endpoint retrieves summary data)

Successful response (200 OK):

````
{ 
  "totalStaff": 150,
  "totalSales": 120000,
  "salesThisMonth": 20
}
````

Python Example Request:

````
import requests

response = requests.get("http://localhost:8000/dashboard")
print(response.status_code)
print(response.json())
````

Python Receiving:

````
import requests

response = requests.get("http://localhost:8000/dashboard")

if response.status_code == 200:
  data = response.json()
  print("Total Staff:", data["totalStaff"])
else:
  print("Request failed:", response.status_code)
````


## Endpoint 2 - Search

Request:

````GET /search?search=<term>````

Required Query Parameter:

search (string)

Successful response (200 OK):
````
{
  "Search": "Al",
  "Results": [
    {
      "firstName": "Alex",
      "lastName": "Peters"
    },
    {
      "firstName": "Alexis",
      "lastName": "Rhine"
    }
  ]
}
````

If no results are found:

````
{
  "Search": "Al",
  "Results": []
}
````
Python Example Request:

````
import requests
response = requests.get("http://localhost:8000/search", params={"search": "<term>"})
print(response.status_code)
print(response.json())
````

Python Receiving:

````
import requests

response = requests.get("http://localhost:8000/search", params={"search": "term"})

if response.status_code == 200:
  data = response.json()
  print("Search Term:", data["Search"])
  print("Results:", data["Results"])
else:
  print("Request failed:", response.status_code)
````

## Endpoint 3 - Refresh

Request:

````
GET /refresh
````

No JSON body (endpoint refreshes summary data)

Successful response (200 OK):
````
{
  "totalStaff": 152,
  "totalSales": 121500,
  "salesThisMonth": 22
}
````
Python Example Request:

````
import requests

response = requests.get("http://localhost:8000/refresh")
print(response.status_code)
print(response.json())
````

Python Receiving:

````
import requests

response = requests.get("http://localhost:8000/refresh")

if response.status_code == 200:
  data = response.json()
  print("Refreshed", data)
else:
  print("Request failed:", response.status_code
````

# UML Sequence Diagram - Dashboard
<img width="1079" height="718" alt="Dashboard UML Sequence" src="https://github.com/user-attachments/assets/52c23dfd-b517-4c82-9eb5-16f98952c9cc" />

# UML Sequence Diagram - Search
<img width="1069" height="621" alt="Search UML Sequence" src="https://github.com/user-attachments/assets/0349c71b-cf7e-49e3-8e2b-1f5c86ba38de" />

# UML Sequence Diagram - Refresh
<img width="1073" height="681" alt="Refresh UML Sequence" src="https://github.com/user-attachments/assets/cc3df397-6c8a-48a4-97a3-f8a59dfbc5b2" />



