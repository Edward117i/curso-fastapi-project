from fastapi import status

# Test para crear una transaccion
def test_create_transaction(client, customer):
    response = client.post(
        "/transactions",
        json={
            "ammount": 100,
            "description": "Compra de producto",
            "customer_id": customer.id
        },
    )
    assert response.status_code == status.HTTP_201_CREATED
    assert response.json()["ammount"] == 100
    assert response.json()["customer_id"] == customer.id

# Test para error al crear transaccion con cliente inexistente
def test_create_transaction_invalid_customer(client):
    response = client.post(
        "/transactions",
        json={
            "ammount": 100,
            "description": "Compra fallida",
            "customer_id": 9999
        },
    )
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json()["detail"] == "Customer does not exist"

# Test para listar transacciones
def test_list_transactions(client, transaction):
    response = client.get("/transactions")
    assert response.status_code == status.HTTP_200_OK
    assert len(response.json()) > 0

# Test para obtener una transaccion por ID
def test_get_transaction(client, transaction):
    response = client.get(f"/transactions/{transaction.id}")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["id"] == transaction.id
    assert response.json()["ammount"] == transaction.ammount
