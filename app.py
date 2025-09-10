from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Olá, DevOps!'

if __name__ == '__main__':
    app.run(debug=True)
    
import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_hello_world(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Ol\xc3\xa1, DevOps!' in response.data # Use bytes para evitar problemas de codificação