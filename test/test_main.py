from src.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hi"}
    
def test_contact():
    res= client.get("/contact")
    assert res.status_code == 200
    assert res.json() == {"message": "Contact now"}