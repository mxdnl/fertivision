import requests

url = 'http://localhost:5000/add-record'

def send(date, time, type):
    data = {
        'time': time,
        'date': date,
        'type': type
    }

    response = requests.post(url, json=data)

    print(response.status_code)
    print(response.json())

send('3/2/2026', '9:37:21 PM', 'discoloration')