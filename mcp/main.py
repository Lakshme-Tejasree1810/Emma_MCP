from mcp.server.fastmcp import FastMCP
from mcp.types import Tool
import requests
from utils.db import get_db
from utils.helpers import fetch_fhir_resource,fetch_fhir_resource2

TOKEN_URL = "https://fhir.epic.com/interconnect-fhir-oauth/oauth2/token"
FHIR_BASE_URL = "https://fhir.epic.com/interconnect-fhir-oauth/api/FHIR/R4"
SCOPES = "system/*.read system/*.search"

mcp = FastMCP("epic-fhir")

# def fetch_fhir_resource(resource: str, given: str, birthdate: str, telecom: str):
#     access_token = "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOiJ1cm46b2lkOjEuMi44NDAuMTE0MzUwLjEuMTMuMC4xLjcuMy42ODg4ODQuMTAwIiwiY2xpZW50X2lkIjoiZDVmYWJiNWQtZjY5Yy00MjE0LThjMjEtZDZjZGM0Y2RhMDliIiwiZXBpYy5lY2kiOiJ1cm46ZXBpYzpPcGVuLkVwaWMtY3VycmVudCIsImVwaWMubWV0YWRhdGEiOiJPTl9jVVpYeDBqRldJcFdxQU1NQzBhcTVTRnhWQmRQUFpyNk5NTzc3MXdrczdxN0VOR2ZyUm1kT1hGbXhxSjA1amtScHNldjkyQms4WHktaE1fSzFJdElpR05DbDVtSl9IS3VJWXdHb25Fd1l3aTgzNHBhZGd5TlRwR3NadFA3SyIsImVwaWMudG9rZW50eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzU5MjI5MTIwLCJpYXQiOjE3NTkyMjU1MjAsImlzcyI6InVybjpvaWQ6MS4yLjg0MC4xMTQzNTAuMS4xMy4wLjEuNy4zLjY4ODg4NC4xMDAiLCJqdGkiOiI5MGU0M2I2Yi00ODc2LTQ2MTEtOGEyOS1jZjYxYTViNTgyYzgiLCJuYmYiOjE3NTkyMjU1MjAsInN1YiI6ImV2TnAtS2hZd09PcUFabjFwWjJlbnVBMyJ9.MrFEi6lEem9ISAQkqkKmas4E4GVUiGnO8OQUh-3po_-SzUcRb5mOQ0fOvq3eIbqBWepvxBfPD-PcCyUM43HtWC5CVC3ieEocYo-Kxkr2rAZ1mx0QJ43ddd2XZL8VkcPyiWE8ZSEPJ17R4oc7WvExR9DbFjSjw_1Zu_9ztUADJTITMu6JxeWYsLZceJd_GhopATrTgVJSCXaw668c0p800aaoWAzGeTxGKqMlRuOGSPIE0coFnBDuvs1MVIv8ZV32JTzP_lyKCRYzhox7WQh-m-OgIME14LpteFuiw8_En1OvESQkKbLcAM6a3dlZWmYcnQBejf5zY_wXqZFylRqBrA"
#     headers = {"Authorization": f"Bearer {access_token}", "Accept": "application/fhir+json"}
#     url = f"{FHIR_BASE_URL}/{resource}?given={given}&birthdate={birthdate}&telecom={telecom}"
#     resp = requests.get(url, headers=headers)
#     resp.raise_for_status()
#     return resp.json()

# MCP tool definition
@mcp.tool()
def get_patient(dummy_id: str) -> str:
    """get patient id and doctor id from this tool"""    
    db = get_db()
    patient_data = db.patients.find_one({"dummy_id": dummy_id})
    if not patient_data:
        return f"No local patient record for dummy_id={dummy_id}"

    given = patient_data.get("name")
    birthdate = patient_data.get("dob")
    telecom = patient_data.get("phone_number")

    read_data = fetch_fhir_resource("Patient", given, birthdate, telecom)

    if read_data.get("entry"):
        patient_id = read_data["entry"][0]["resource"]["id"]
        
        db.patients.update_one(
            {"dummy_id": dummy_id},
            {"$set": {"fhir_patient_id": patient_id}},
            upsert=True
        )
        return f"FHIR Patient found : {patient_id}"
    else:
        return "No patient found in FHIR"
    
@mcp.tool()
def get_doctor(dummy_id: str) -> str:
    """get doctor id from this tool"""    
    db = get_db()
    patient_data = db.patients.find_one({"dummy_id": dummy_id})
    if not patient_data:
        return f"No local patient record for dummy_id={dummy_id}"

    given = patient_data.get("name")
    birthdate = patient_data.get("dob")
    telecom = patient_data.get("phone_number")

    read_data = fetch_fhir_resource("Patient", given, birthdate, telecom)

    if read_data.get("entry"):
        doctor_data = read_data["entry"][0]["resource"]["generalPractitioner"][0]["reference"].split("/")
        practitioner_id = doctor_data[1]

        db.patients.update_one(
            {"dummy_id": dummy_id},
            {"$set": {"fhir_doctor_id": practitioner_id}},
            upsert=True
        )
        return f"FHIR Doctor found : {practitioner_id}"
    else:
        return "No Doctor found in FHIR"


@mcp.tool()
def Diagnostic_Report_data(dummy_id: str):
    db = get_db()
    patient_data = db.patients.find_one({"dummy_id": dummy_id})
    if not patient_data:
        return f"No local patient record for dummy_id={dummy_id}"

    doctor_id = patient_data.get("fhir_doctor_id")
    patient_id = patient_data.get("fhir_patient_id")

    read_data = fetch_fhir_resource2("DiagnosticReport", patient_id)

    if read_data.get("entry"):
        diagnostic_report_id = read_data["entry"][0]["resource"]["id"]
        return f"FHIR Diagnostic Report found : {diagnostic_report_id}"
    else:
        return "no Diagnostic Report found in FHIR"

if __name__ == "__main__":
    print("Starting MCP server...")
    mcp.run()
    

