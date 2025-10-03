import requests

TOKEN_URL = "https://fhir.epic.com/interconnect-fhir-oauth/oauth2/token"
FHIR_BASE_URL = "https://fhir.epic.com/interconnect-fhir-oauth/api/FHIR/R4"
SCOPES = "system/*.read system/*.search"

token="eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOiJ1cm46b2lkOjEuMi44NDAuMTE0MzUwLjEuMTMuMC4xLjcuMy42ODg4ODQuMTAwIiwiY2xpZW50X2lkIjoiZDVmYWJiNWQtZjY5Yy00MjE0LThjMjEtZDZjZGM0Y2RhMDliIiwiZXBpYy5lY2kiOiJ1cm46ZXBpYzpPcGVuLkVwaWMtY3VycmVudCIsImVwaWMubWV0YWRhdGEiOiJRc2tjUTVxMExuWlQ5Rm0wazJNVHlCRWhnWm45TURBaHJXQ3ppNTJWX0VzVXZZU3BiQzFyek5JS0dDb3RYVlhYb05WNFg0bnhzQkVEcmt2LTdsakNPRFZ5QWwwaEJvNW5HUlJ1SnBqeDB0Z2RGdWlwR0I1eUdENUJLTnJ1LTBnYyIsImVwaWMudG9rZW50eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzU5NDcyNTAyLCJpYXQiOjE3NTk0Njg5MDIsImlzcyI6InVybjpvaWQ6MS4yLjg0MC4xMTQzNTAuMS4xMy4wLjEuNy4zLjY4ODg4NC4xMDAiLCJqdGkiOiI2YmU5YjlkNS02OTY3LTQ2NTAtODU1YS0zMDQyMGU0MmJhZjUiLCJuYmYiOjE3NTk0Njg5MDIsInN1YiI6ImV2TnAtS2hZd09PcUFabjFwWjJlbnVBMyJ9.dxzoIoTBRhFSyo95rlyRFSsvOvd4Am5A2XDzoVGFbuOCnzQQpIAFxa6R4PrYmWlTSc8T3eUTHmAqBMICXNQ3LpVEtOSzJiCL_R1y26nTCSZ1Qze49Rq3xerTqBZGf9s_GWVlDSJhDPaZGCnLAw50bCyZDWCv4EEcNnIgGfmb_aeWlBD5qCmK833S1Zx5VgIz-V1phQv6HWVRblh34_nDjkTd9Xbor2yPXnH8Df5CIbGf0_NEkoZL2tXPv_szQeq5TtoQ9u1kviClEnFveVB-zPzPNXyq64RlRiqrP2nUWHXjYzT5akQe66PDFIamPQrszxShltyC8719O8bmqbmMwg"

def fetch_fhir_resource(resource: str, given: str, birthdate: str, telecom: str):
    access_token = token
    headers = {"Authorization": f"Bearer {access_token}", "Accept": "application/fhir+json"}
    url = f"{FHIR_BASE_URL}/{resource}?given={given}&birthdate={birthdate}&telecom={telecom}"
    resp = requests.get(url, headers=headers)
    resp.raise_for_status()
    return resp.json()

def fetch_fhir_resource2(resource: str, patient_id: str):
    access_token = token
    headers = {"Authorization": f"Bearer {access_token}", "Accept": "application/fhir+json"}
    url = f"{FHIR_BASE_URL}/{resource}?patient={patient_id}"
    resp = requests.get(url, headers=headers)
    resp.raise_for_status()
    print("data",resp.json())
    return resp.json()
# fetch_fhir_resource2("DiagnosticReport","eJzlzKe3KPzAV5TtkxmNivQ3")
