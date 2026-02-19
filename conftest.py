import pytest
import requests
import random
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


# 🔹 SELENIUM DRIVER FIXTURE
@pytest.fixture(scope="function")
def driver():

    options = Options()
    options.add_argument("--incognito")  # NEMA zapamćene sesije
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    driver.delete_all_cookies()

    yield driver

    driver.quit()


# 🔹 USER DATA FIXTURE (API)
@pytest.fixture(scope="session")
def user_data():

    # 1️⃣ Uzmi domain
    domains = requests.get("https://api.mail.tm/domains")
    domain = domains.json()["hydra:member"][0]["domain"]

    # 2️⃣ Generiši email
    email = f"aleksej{random.randint(100000,999999)}@{domain}"
    password = "Jaka@123"

    # 3️⃣ Kreiraj nalog
    payload = {"address": email, "password": password}
    response = requests.post("https://api.mail.tm/accounts", json=payload)

    if response.status_code != 201:
        pytest.skip("Unable to create account (rate limit?)")

    # 4️⃣ Kreiraj token
    token_response = requests.post(
        "https://api.mail.tm/token",
        json=payload
    )

    if token_response.status_code != 200:
        pytest.skip("Unable to create token (possible rate limit)")

    token = token_response.json()["token"]

    print("\n=== TEST ACCOUNT ===")
    print("Email:", email)
    print("Password:", password)
    print("====================\n")

    return {
        "email": email,
        "password": password,
        "token": token
    }
