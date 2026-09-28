def test_index(client):
    response = client.get('/contact')
    assert response.status_code == 200
    assert 'Vous pouvez me contacter à l\'adresse remilegoat@triple.t.brainrot.com'.encode() in response.data


