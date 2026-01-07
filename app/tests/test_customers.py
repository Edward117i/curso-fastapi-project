from fastapi import status

# test para crear un cliente (aquí sí probamos el POST manualmente)
def test_create_customer(client):
    response = client.post(
        "/customers",
        json={
            "name": "Edward",
            "email": "nuevo@gmail.com",
            "age": 26,
        },
    )
    assert response.status_code == status.HTTP_201_CREATED

# Usamos el fixture 'customer' para probar la lectura
def test_read_customer(client, customer):
    # 'customer' ya existe gracias al fixture de conftest.py
    response_read = client.get(f"/customers/{customer.id}")
    assert response_read.status_code == status.HTTP_200_OK
    assert response_read.json()["name"] == customer.name

# Usamos el fixture 'customer' para probar la eliminación
def test_delete_customer(client, customer):
    response_delete = client.delete(f"/customers/{customer.id}")
    assert response_delete.status_code == status.HTTP_204_NO_CONTENT

# Usamos el fixture 'customer' para probar la actualización
def test_update_customer(client, customer):
    # CAMBIO: Usamos .patch() en lugar de .put()
    response_update = client.patch(
        f"/customers/{customer.id}", 
        json={"name": "Edward Updated"}
    )
    # Según tu router, devuelves 201 al actualizar
    assert response_update.status_code == status.HTTP_201_CREATED
    assert response_update.json()["name"] == "Edward Updated"

# test para listar todos los clientes
def test_list_customer(client, customer):
    response = client.get("/customers")
    assert response.status_code == status.HTTP_200_OK
    assert len(response.json()) > 0