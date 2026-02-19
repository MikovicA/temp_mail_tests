import requests


def test_create_token(user_data):
    """
    Test: Provera da li /token endpoint vraća validan token
    Uslov: Korisnik mora biti kreiran
    Očekivano: Status 200 i validan token
    """

    #Prilikom testiranja javnog API-ja došlo je do 429 greške jer je više testova kreiralo nove naloge. Rešio sam problem tako što sam optimizovao testove da koriste session-scoped fixture i jedan korisnik po test sesiji.

    payload = {
        "address": user_data["email"],
        "password": user_data["password"]
    }

    response = requests.post(
        "https://api.mail.tm/token",
        json=payload
    )

    assert response.status_code == 200

    data = response.json()

    assert "token" in data
    assert isinstance(data["token"], str)
    assert len(data["token"]) > 0
 
