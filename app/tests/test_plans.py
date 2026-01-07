from fastapi import status

# Test para crear un plan
def test_create_plan(client):
    response = client.post(
        "/plans",
        json={
            "name": "Plan Premium",
            "price": 500,
            "description": "Acceso total",
            "is_active": True
        },
    )
    assert response.status_code == status.HTTP_201_CREATED
    assert response.json()["name"] == "Plan Premium"

# Test para listar todos los planes
def test_list_plans(client, plan):
    response = client.get("/plans")
    assert response.status_code == status.HTTP_200_OK
    assert len(response.json()) > 0

# Test para listar planes activos
def test_list_active_plans(client, plan):
    response = client.get("/plans/active")
    assert response.status_code == status.HTTP_200_OK
    # El fixture 'plan' es activo por defecto
    assert any(p["id"] == plan.id for p in response.json())

# Test para listar planes inactivos
def test_list_inactive_plans(client, plan, session):
    # Desactivamos el plan para probar
    plan.is_active = False
    session.add(plan)
    session.commit()
    
    response = client.get("/plans/inactive")
    assert response.status_code == status.HTTP_200_OK
    assert any(p["id"] == plan.id for p in response.json())

# Test para obtener un plan por ID
def test_get_plan(client, plan):
    response = client.get(f"/plans/{plan.id}")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["name"] == plan.name

# Test para actualizar un plan
def test_update_plan(client, plan):
    response = client.patch(
        f"/plans/{plan.id}",
        json={"name": "Plan Modificado", "price": 150}
    )
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["name"] == "Plan Modificado"
    assert response.json()["price"] == 150
