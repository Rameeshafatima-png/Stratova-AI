from fastapi.testclient import TestClient
from app.main import app
c=TestClient(app)
def test_health():
    r=c.get('/api/health');assert r.status_code==200 and r.json()['status']=='ok'
def test_root():
    r=c.get('/');assert r.status_code==200 and 'Stratova AI' in r.text
