import pytest
from app import app, calculate_employment


@pytest.fixture
def client():
    app.config.update(TESTING=True)
    return app.test_client()


def test_calculate_employment():
    result = calculate_employment(1000, 5, 1607, 2.5)
    assert result["required_etp"] == 1.56
    assert result["gap_etp"] == -3.44


def test_evaluate_api(client):
    response = client.post('/api/evaluate', json={
        'stage': 'tri',
        'volume_tonnes': 1000,
        'current_workers': 1,
        'annual_hours': 1607,
    })
    assert response.status_code == 200
    assert response.get_json()['required_etp'] == 1.56


def test_invalid_stage(client):
    response = client.post('/api/evaluate', json={'stage': 'inconnue'})
    assert response.status_code == 400


def test_negative_volume(client):
    response = client.post('/api/evaluate', json={
        'stage': 'tri',
        'volume_tonnes': -1,
        'current_workers': 0,
        'annual_hours': 1607,
    })
    assert response.status_code == 400
