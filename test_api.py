import requests

BASE_API = 'https://automationexercise.com/api'

def test_get_products_api():
    res = requests.get(f'{BASE_API}/productsList')
    assert res.status_code == 200
    assert res.elapsed.total_seconds() < 3.0
    data = res.json()
    assert data['responseCode'] == 200
    assert len(data['products']) > 0

def test_search_product_api_valid():
    res = requests.post(f'{BASE_API}/searchProduct', data={'search_product': 'top'})
    assert res.status_code == 200
    assert res.json()['responseCode'] == 200

def test_search_product_api_missing_param():
    res = requests.post(f'{BASE_API}/searchProduct')
    data = res.json()
    assert data['responseCode'] == 400
    assert 'Bad request' in data['message']

def test_login_api_invalid_user():
    res = requests.post(f'{BASE_API}/verifyLogin', data={'email': 'no@user.com', 'password': '123'})
    assert res.json()['responseCode'] == 404
