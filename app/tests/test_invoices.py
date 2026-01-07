from fastapi import status

# Test para crear una factura (mock endpoint)
def test_create_invoice(client, customer, transaction):
    # Ya que Invoice en el router solo devuelve lo que recibe,
    # mandamos un JSON que coincida con la estructura
    invoice_data = {
        "id": 1,
        "customer_id": customer.id,
        "transactions": [
            {
                "id": transaction.id,
                "ammount": transaction.ammount,
                "description": transaction.description,
                "customer_id": transaction.customer_id
            }
        ],
        "total": transaction.ammount
    }
    
    response = client.post("/invoice", json=invoice_data)
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["id"] == 1
    assert response.json()["total"] == transaction.ammount
    assert len(response.json()["transactions"]) == 1
