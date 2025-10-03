import jwt, time, uuid, requests
def generate_access_token():
    client_id = "d5fabb5d-f69c-4214-8c21-d6cdc4cda09b"
    aud = "https://fhir.epic.com/interconnect-fhir-oauth/oauth2/token"

    payload = {
        "iss": client_id,
        "sub": client_id,
        "aud": aud,
        "jti": str(uuid.uuid4()),
        "exp": int(time.time()) + 300
    }

    with open("privatekey.pem", "r") as f:
        private_key = f.read()

    assertion = jwt.encode(payload, private_key, algorithm="RS384")

    token_url = aud
    data = {
        "grant_type": "client_credentials",
        "client_assertion_type": "urn:ietf:params:oauth:client-assertion-type:jwt-bearer",
        "client_assertion": assertion,
        "scope": "system/*.read"
    }

    resp = requests.post(token_url, data=data)
    print("Status:", resp.status_code)
    response=resp.json()
    print(response)
    access_token=response.get("access_token")
    print(access_token)
    return access_token