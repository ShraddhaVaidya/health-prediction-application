import requests

BASE_URL = "http://127.0.0.1:8000"


def get_patients():
    response = requests.get(f"{BASE_URL}/patients")
    return response.json()


def create_patient(data):
    return requests.post(f"{BASE_URL}/patients", json=data)


def update_patient(patient_id, data):
    return requests.put(f"{BASE_URL}/patients/{patient_id}", json=data)


def delete_patient(patient_id):
    return requests.delete(f"{BASE_URL}/patients/{patient_id}")


def get_patient(patient_id):
    return requests.get(f"{BASE_URL}/patients/{patient_id}")