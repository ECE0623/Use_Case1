import requests

BASE_URL = "http://127.0.0.1:5000/api/incident"

def create_incident(short_description, details=''):
    payload = {
        'short_description': short_description,
        'details': details
    }
    response = requests.post(BASE_URL, json=payload)
    print(f"Status code: {response.status_code}")
    print("Response:", response.json())

def list_incidents():
    response = requests.get(BASE_URL)
    print(f"Status code: {response.status_code}")
    print("All incidents:", response.json())

if __name__ == "__main__":
    # Example usage
    create_incident("Test incident from POC", "This is just a test.")
    list_incidents()