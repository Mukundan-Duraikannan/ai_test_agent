import requests


def send_message(endpoint: str, message: str, session_id: str):

    payload = {"message": message,"session_id": session_id}
    response = requests.post(endpoint, json=payload)
    return response.json()