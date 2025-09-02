import requests
import json
import sys


api_url = "http://127.0.0.1:8000/primes/"
username = "admin"
password = "password"


obj = {"input_numbers": [int(n) for n in sys.argv[1:]]}


response = requests.post(api_url, json=obj, auth=(username, password))


if response.status_code != 200:
    print(f"Σφάλμα: {response.status_code} - {response.text}")
    sys.exit(1)


result = response.json()


if "result" not in result or not isinstance(result["result"], list):
    print("Λάθος απάντηση από το API! Δομή JSON:", json.dumps(result, indent=2))
    sys.exit(1)


print(json.dumps(result, indent=2))
