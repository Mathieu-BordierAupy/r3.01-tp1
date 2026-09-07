def test_about(client, testapp):
    response = client.get('/about')
    assert response.status_code == 200
    assert f'{testapp.config['ABOUT']}'.encode() in response.data
