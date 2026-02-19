import requests


def test_get_domains():
    """
    Test: Provera da li endpoint /domains vraća status 200
    Očekivano: Status code 200 i bar jedan domen u odgovoru
    """

    response = requests.get("https://api.mail.tm/domains")

    assert response.status_code == 200

    data = response.json()

    assert "hydra:member" in data
    assert len(data["hydra:member"]) > 0
