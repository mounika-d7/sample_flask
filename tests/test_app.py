import app

def test_home_route():
    client = app.app.test_client()
    response = client.get('/')
    assert response.status_code == 200
    assert b'Hello, Mounika!' in response.data
