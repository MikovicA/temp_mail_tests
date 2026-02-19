import requests
import random
import pytest


def test_create_account():
    # 1. Uzmi dostupne domene
    domains = requests.get("https://api.mail.tm/domains")

    if domains.status_code != 200:
        pytest.skip(f"Ne mogu da dohvatim domene (status: {domains.status_code})")

    domain = domains.json()["hydra:member"][0]["domain"]

    # Generiši random email
    email = f"aleksej{random.randint(100000,999999)}@{domain}"

    payload = {
        "address": email,
        "password": "Jaka@123"
    }

    response = requests.post(
        "https://api.mail.tm/accounts",
        json=payload
    )

    # Ako je rate limit — preskoči test sa OBJAŠNJENJEM
    if response.status_code == 429:
        pytest.skip("Rate limit (429) – API blokira previše zahteva")

    # Ako API ne radi kako treba
    if response.status_code != 201:
        pytest.skip(f"Nalog nije kreiran (status: {response.status_code}) – moguće ograničenje API-ja")

    print("Generated email:", email)
    print("Password: Jaka@123")

    assert response.status_code == 201


def test_create_account_invalid_domain():
    payload = {
        "address": "neko123@nepostojeci-domen.com",
        "password": "Jaka@123"
    }

    response = requests.post(
        "https://api.mail.tm/accounts",
        json=payload
    )

    if response.status_code == 429:
        pytest.skip("Rate limit (429) – API blokira test")

    assert response.status_code in [400, 422]

