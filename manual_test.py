import requests
import json

base_url = "http://localhost:5000"

print("Testing episodes endpoint...")
response = requests.get(f"{base_url}/episodes")
print(f"Status: {response.status_code}")
print(json.dumps(response.json(), indent=2))

print("\nTesting specific episode...")
response = requests.get(f"{base_url}/episodes/1")
print(f"Status: {response.status_code}")
print(json.dumps(response.json(), indent=2))

print("\nTesting guests endpoint...")
response = requests.get(f"{base_url}/guests")
print(f"Status: {response.status_code}")
print(json.dumps(response.json(), indent=2))

print("\nTesting create appearance...")
data = {"rating": 4, "episode_id": 1, "guest_id": 3}
response = requests.post(f"{base_url}/appearances", json=data)
print(f"Status: {response.status_code}")
print(json.dumps(response.json(), indent=2))