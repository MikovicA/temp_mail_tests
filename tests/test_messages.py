import requests


def test_get_messages(user_data):
    """
    Test: Dohvatanje poruka za ulogovanog korisnika
    """

    headers = {
        "Authorization": f"Bearer {user_data['token']}"
    }

    response = requests.get(
        "https://api.mail.tm/messages",
        headers=headers
    )

    assert response.status_code == 200
    assert "hydra:member" in response.json()
